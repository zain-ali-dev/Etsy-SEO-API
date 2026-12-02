// A small eStats API client for Node.js 18+ (built-in fetch). Use it from server code only:
// never ship your API key to a browser.
//
//   export ESTATS_API_KEY="est_..."
//   node examples.mjs
import { readFile } from 'node:fs/promises';
import { extname } from 'node:path';

const API_BASE = 'https://estats.info/api/v1/agent/tools';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export class EstatsError extends Error {
  constructor(code, message, status) {
    super(`${code}: ${message}`);
    Object.assign(this, { code, status });
  }
}

export class Estats {
  constructor({ apiKey = process.env.ESTATS_API_KEY, base = API_BASE, timeoutMs = 120_000 } = {}) {
    if (!apiKey?.startsWith('est_')) throw new Error('Set ESTATS_API_KEY to your eStats API key (est_...).');
    Object.assign(this, { apiKey, base, timeoutMs });
  }

  async #request(method, url, body) {
    const res = await fetch(url, {
      method,
      headers: { Authorization: `Bearer ${this.apiKey}`, 'Content-Type': 'application/json' },
      body: body === undefined ? undefined : JSON.stringify(body),
      signal: AbortSignal.timeout(this.timeoutMs),
    });
    const data = await res.json().catch(() => ({ ok: false, error: 'bad_response', message: `HTTP ${res.status}` }));
    return { res, data };
  }

  /** Every tool your key can use, as OpenAI-style function definitions. */
  async tools() {
    const { res, data } = await this.#request('GET', this.base);
    if (!data.ok) throw new EstatsError(data.error, data.message, res.status);
    return data.tools;
  }

  /** Run one tool and return its result. Waits and retries when the rate limit is hit. */
  async run(tool, params = {}) {
    for (let attempt = 0; ; attempt++) {
      const { res, data } = await this.#request('POST', `${this.base}/${tool}`, params);
      if (res.status === 429 && data.error === 'rate_limited' && attempt < 3) {
        await sleep(Number(res.headers.get('retry-after') || 5) * 1000);
        continue;
      }
      if (!data.ok) throw new EstatsError(data.error, data.message, res.status);
      return data.result;
    }
  }

  /** Run a long-running tool, then poll its check tool while the status is "processing". */
  async runUntilDone(tool, checkTool, idField, params = {}, pollMs = 20_000) {
    let result = await this.run(tool, params);
    while (result?.status === 'processing') {
      await sleep(pollMs);
      result = await this.run(checkTool, { [idField]: result[idField] });
    }
    return result;
  }

  /** A local image file as a data: URL, for the image_base64 parameter. */
  static async imageBase64(path) {
    const ext = extname(path).slice(1).toLowerCase() || 'png';
    const mime = ext === 'jpg' || ext === 'jpeg' ? 'image/jpeg' : `image/${ext}`;
    return `data:${mime};base64,${(await readFile(path)).toString('base64')}`;
  }
}
