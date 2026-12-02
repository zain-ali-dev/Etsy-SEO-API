<?php
// Run:  ESTATS_API_KEY="est_..." php examples.php
require __DIR__ . '/EstatsClient.php';

$estats = new EstatsClient();

function show(string $title, $value): void
{
    echo "\n=== $title ===\n", substr(json_encode($value, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), 0, 1500), "\n";
}

try {
    show('Keyword research', $estats->run('keyword_research', ['keyword' => 'personalized necklace']));
    show('13 tags', $estats->run('generate_tags', ['product' => 'handmade ceramic coffee mug']));
    show('Shop analysis', $estats->run('analyze_shop', ['shop' => 'ExampleShopName']));

    // Remove the background from your own image: pass a link or a local file as argv[1].
    if (isset($argv[1])) {
        $image = strpos($argv[1], 'https://') === 0
            ? ['image' => $argv[1]]
            : ['image_base64' => EstatsClient::imageBase64($argv[1])];
        $cut = $estats->run('remove_background', $image);
        echo "Transparent PNG (valid 24 h): {$cut['download_url']}\n";
    }

    // Add a launch to the content calendar
    show('Calendar', $estats->run('add_calendar_item', [
        'title' => "Launch Valentine's collection",
        'date' => '2027-01-15',
        'type' => 'listing',
    ]));

    show('Usage left', $estats->run('get_usage'));
} catch (EstatsException $e) {
    fwrite(STDERR, "eStats error ({$e->httpStatus} {$e->errorCode}): {$e->getMessage()}\n");
    exit(1);
}
