<?php
/**
 * A small eStats API client for PHP 7.4+ (ext-curl, ext-json).
 *
 *   export ESTATS_API_KEY="est_..."
 *   php examples.php
 *
 * Docs: https://estats.info/developers
 */

class EstatsException extends RuntimeException
{
    public string $errorCode;
    public int $httpStatus;

    public function __construct(string $errorCode, string $message, int $httpStatus)
    {
        parent::__construct("$errorCode: $message");
        $this->errorCode = $errorCode;
        $this->httpStatus = $httpStatus;
    }
}

class EstatsClient
{
    private string $apiKey;
    private string $base;
    private int $timeout;

    public function __construct(?string $apiKey = null, string $base = 'https://estats.info/api/v1/agent/tools', int $timeout = 120)
    {
        $this->apiKey = $apiKey ?? (getenv('ESTATS_API_KEY') ?: '');
        if (strpos($this->apiKey, 'est_') !== 0) {
            throw new InvalidArgumentException('Set ESTATS_API_KEY to your eStats API key (est_...).');
        }
        $this->base = rtrim($base, '/');
        $this->timeout = $timeout;
    }

    /** Every tool your key can use, as OpenAI-style function definitions. */
    public function tools(): array
    {
        [$status, , $data] = $this->request('GET', $this->base);
        return $this->unwrap($status, $data)['tools'];
    }

    /** Run one tool and return its result. Waits and retries when the rate limit is hit. */
    public function run(string $tool, array $params = [])
    {
        for ($attempt = 0; ; $attempt++) {
            [$status, $headers, $data] = $this->request('POST', "{$this->base}/{$tool}", $params);
            if ($status === 429 && ($data['error'] ?? '') === 'rate_limited' && $attempt < 3) {
                sleep((int) ($headers['retry-after'] ?? 5));
                continue;
            }
            return $this->unwrap($status, $data)['result'];
        }
    }

    /** Run a long-running tool, then poll its check tool while the status is "processing". */
    public function runUntilDone(string $tool, string $checkTool, string $idField, array $params = [], int $pollSeconds = 20)
    {
        $result = $this->run($tool, $params);
        while (is_array($result) && ($result['status'] ?? '') === 'processing') {
            sleep($pollSeconds);
            $result = $this->run($checkTool, [$idField => $result[$idField]]);
        }
        return $result;
    }

    /** A local image file as a data: URL, for the image_base64 parameter. */
    public static function imageBase64(string $path): string
    {
        $mime = mime_content_type($path) ?: 'image/png';
        return "data:$mime;base64," . base64_encode(file_get_contents($path));
    }

    private function request(string $method, string $url, ?array $body = null): array
    {
        $headers = [];
        $ch = curl_init($url);
        $opts = [
            CURLOPT_CUSTOMREQUEST => $method,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => $this->timeout,
            CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . $this->apiKey, 'Content-Type: application/json'],
            CURLOPT_HEADERFUNCTION => function ($ch, $line) use (&$headers) {
                $parts = explode(':', $line, 2);
                if (count($parts) === 2) {
                    $headers[strtolower(trim($parts[0]))] = trim($parts[1]);
                }
                return strlen($line);
            },
        ];
        if ($body !== null) {
            // (object) keeps an empty body as {} instead of [].
            $opts[CURLOPT_POSTFIELDS] = json_encode($body ?: (object) []);
        }
        curl_setopt_array($ch, $opts);
        $raw = curl_exec($ch);
        if ($raw === false) {
            $error = curl_error($ch);
            curl_close($ch);
            throw new EstatsException('network_error', $error, 0);
        }
        $status = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);
        $data = json_decode($raw, true);
        return [$status, $headers, is_array($data) ? $data : ['ok' => false, 'error' => 'bad_response', 'message' => "HTTP $status"]];
    }

    private function unwrap(int $status, array $data): array
    {
        if (empty($data['ok'])) {
            throw new EstatsException($data['error'] ?? 'error', $data['message'] ?? '', $status);
        }
        return $data;
    }
}
