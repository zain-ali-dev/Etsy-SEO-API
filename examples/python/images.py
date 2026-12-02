"""Image tools: generate product photos without SynthID, remove SynthID / background from your own image, write alt text.

    export ESTATS_API_KEY="est_..."
    python images.py generate "gold name necklace on linen, soft daylight"
    python images.py synthid path/to/image.png        # or an https:// link
    python images.py background path/to/photo.jpg
    python images.py alt path/to/photo.jpg

Download links in the results expire after 24 hours.
"""
import sys

from estats_client import Estats

estats = Estats()


def image_arg(value: str) -> dict:
    """A link goes in `image`; a local file goes in `image_base64`."""
    return {"image": value} if value.startswith("https://") else {"image_base64": Estats.image_base64(value)}


def main(action: str, value: str):
    if action == "generate":
        result = estats.run_until_done("generate_image", "get_generated_images", "batch_id",
                                       prompt=value, count=2, remove_synthid=True)
        for image in result["images"]:
            print(image["status"], image.get("download_url"), "SynthID:", image.get("synthid"))
    elif action == "synthid":
        result = estats.run_until_done("remove_synthid", "check_synthid_removal", "task_id", **image_arg(value))
        print(result["status"], result.get("download_url") or result.get("error"))
    elif action == "background":
        print(estats.run("remove_background", **image_arg(value))["download_url"])
    elif action == "alt":
        print(estats.run("generate_alt_text", tags=True, **image_arg(value)))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], " ".join(sys.argv[2:]))
