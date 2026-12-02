# Long-running tools

Most tools answer in one request. Three kinds of work can take longer than a normal HTTP call:

| Start with | Check with | Typical time |
|---|---|---|
| [`generate_image`](tools/generate_image.md) | [`get_generated_images`](tools/get_generated_images.md) (`batch_id`) | 20–90 s |
| [`remove_synthid`](tools/remove_synthid.md) | [`check_synthid_removal`](tools/check_synthid_removal.md) (`task_id`) | 20–120 s |
| [`run_automation`](tools/run_automation.md) | [`get_automation_run`](tools/get_automation_run.md) (`run_id`) | depends on the workflow |

## How it works

The start tool **waits about 40 seconds** for the work to finish:

- **Finished in time:** you get the final result right away, for example `status: "completed"` with `download_url`s.
- **Still running:** you get `status: "processing"`, an id, and a `next_step` that says which tool to call:

```json
{
  "ok": true,
  "tool": "generate_image",
  "result": {
    "batch_id": "IMG-BATCH-…",
    "status": "processing",
    "images": [{ "job_id": "IMG-…", "status": "processing", "synthid": "processing" }],
    "next_step": "Still working. Call get_generated_images with batch_id IMG-BATCH-… in about 20 seconds."
  }
}
```

Call the check tool every 15–30 seconds until `status` is no longer `processing`. AI assistants connected over MCP do this on their own.

## Polling example (Python)

```python
import os, time, requests

API = "https://estats.info/api/v1/agent/tools"
H = {"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"}

def run(tool, **params):
    data = requests.post(f"{API}/{tool}", headers=H, json=params, timeout=120).json()
    if not data.get("ok"):
        raise RuntimeError(data.get("message"))
    return data["result"]

result = run("generate_image", prompt="gold name necklace on linen, soft daylight", count=2, remove_synthid=True)
while result.get("status") == "processing":
    time.sleep(20)
    result = run("get_generated_images", batch_id=result["batch_id"])

for image in result["images"]:
    print(image["status"], image.get("download_url"), "SynthID:", image.get("synthid"))
```

The same loop in other languages is in [`examples/`](../examples) (`generate_images` in each client).

## Results

### `generate_image` / `get_generated_images`

| Field | Meaning |
|---|---|
| `batch_id` | `IMG-BATCH-…`, the id for `get_generated_images` |
| `status` | `processing` or `completed` (the whole batch) |
| `images[].job_id` | `IMG-…`, one per image. Pass it to `remove_synthid` as `image` to clean that image later. |
| `images[].status` | `processing`, `completed` or `failed` |
| `images[].download_url` | PNG link, valid 24 hours (`expires_at`) |
| `images[].synthid` | `removed`, `processing`, `failed` or `not_removed` |
| `images[].original_download_url` | the image before SynthID removal (when it was removed) |
| `images[].error` | why an image failed |

### `remove_synthid` / `check_synthid_removal`

| Field | Meaning |
|---|---|
| `task_id` | the id for `check_synthid_removal` |
| `status` | `processing`, `removed` or `failed` |
| `download_url` / `expires_at` | the cleaned image, valid 24 hours |
| `quota_remaining` | SynthID removal credits left (for uploaded or linked images) |
| `error` | why it failed |

### `run_automation` / `get_automation_run`

`run_automation` returns the finished run, or `status: "processing"` with `run_status` (`queued` or `running`) and a `next_step`.
`get_automation_run` returns the run as stored: `status` is `queued`, `running`, `success`, `error` or `cancelled`, with `error`, timings and each step's output.

## Download links

Image results are **signed links that expire after 24 hours** (`expires_at`). Anyone with the link can download the file
until then, so treat links as private. Download and store files you want to keep.
