"""RunningHub video provider (AI app 2104429390825304066, OpenAPI v2).

Runs the app with the source image URL as the first frame (RunningHub
downloads it) and the prompt as its text, then polls the task and returns the
first video result URL. A local file, such as the previous part's last frame,
is uploaded first and its download URL goes to the app instead.

Docs: https://www.runninghub.ai/runninghub-api-doc-en/
"""

import json
import mimetypes
import os
import time
import uuid
from urllib.parse import quote, urlsplit, urlunsplit

from common import api_post, local_path

API = "https://www.runninghub.ai/openapi/v2"
APP_ID = "2104429390825304066"

VIDEO_TYPES = ("mp4", "mov", "m4v", "webm", "mkv")


def generate(api_key, prompt, image_url):
    """Run the app on *image_url* (URL or local file) with *prompt*; return the result video URL."""
    if not image_url.startswith(("http://", "https://")):
        image_url = _upload(api_key, local_path(image_url))
        if not image_url:
            return None

    payload = {
        "nodeInfoList": [
            {"nodeId": "37", "fieldName": "image", "fieldValue": image_url},
            {"nodeId": "47", "fieldName": "value", "fieldValue": "0.5"},
            {"nodeId": "75", "fieldName": "value", "fieldValue": "15"},
            {"nodeId": "41", "fieldName": "prompt", "fieldValue": prompt},
            {"nodeId": "124", "fieldName": "unet_name", "fieldValue": "minimax_h3_hybrid_fl2va_ref2va_b25-49-int8_r.safetensors"},
            {"nodeId": "81", "fieldName": "lora_name", "fieldValue": "MysticXXX_MMH3-V4.safetensors"},
            {"nodeId": "81", "fieldName": "strength_model", "fieldValue": "0.4000000000000001"},
            # Keep the space before ".safetensors": it matches the LoRA's name on RunningHub.
            {"nodeId": "107", "fieldName": "lora_name", "fieldValue": "HMNSFW-AIO-V2.5 .safetensors"},
            {"nodeId": "107", "fieldName": "strength_model", "fieldValue": "0.5000000000000001"},
            {"nodeId": "120", "fieldName": "lora_name", "fieldValue": "H3_Motion_BoosterV2.safetensors"},
            {"nodeId": "120", "fieldName": "strength_model", "fieldValue": "0"},
            {"nodeId": "80", "fieldName": "text", "fieldValue": "dynv2,"},
            {"nodeId": "101", "fieldName": "value", "fieldValue": "false"},
        ],
        "instanceType": "default",
        "usePersonalQueue": "false",
    }
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    code, body = api_post(f"{API}/run/ai-app/{APP_ID}", headers, payload)
    task_id = body.get("taskId")
    if not task_id:
        print(f"RunningHub submit failed ({code}): {json.dumps(body, ensure_ascii=False)[:500]}")
        return None
    print(f"RunningHub submitted ({code}): taskId={task_id}")

    # Videos take minutes, not seconds: poll every 10 s for up to an hour rather than abandon a paid task.
    for i in range(360):
        time.sleep(10)
        try:
            _, body = api_post(f"{API}/query", headers, {"taskId": task_id})
        except OSError as exc:  # network blip: keep polling rather than lose a paid task
            print(f"RunningHub poll {i}: {exc}")
            continue
        status = (body.get("status") or "").upper()
        print(f"RunningHub poll {i}: status={status or json.dumps(body, ensure_ascii=False)[:300]}")
        if status == "SUCCESS":
            return _video_url(body)
        if status == "FAILED":
            print(f"RunningHub failed: {json.dumps(body, ensure_ascii=False)[:500]}")
            return None

    print(f"RunningHub gave up waiting for taskId={task_id}")
    return None


def _upload(api_key, path):
    """Upload a local image file; return a URL RunningHub can download it from (valid for a day)."""
    boundary = uuid.uuid4().hex
    # A fixed name keeps quotes and non-ASCII out of the form header; the extension tells RunningHub the type.
    name = "image" + os.path.splitext(path)[1].lower()
    mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
    with open(path, "rb") as handle:
        form = (
            f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
            f"Content-Type: {mime}\r\n\r\n"
        ).encode() + handle.read() + f"\r\n--{boundary}--\r\n".encode()
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": f"multipart/form-data; boundary={boundary}"}
    code, body = api_post(f"{API}/media/upload/binary", headers, form)
    url = (body.get("data") or {}).get("download_url")
    if body.get("code") != 0 or not url:  # errors arrive as HTTP 200 too
        print(f"RunningHub upload failed ({code}): {json.dumps(body, ensure_ascii=False)[:500]}")
        return None
    print(f"RunningHub uploaded {path}: {url.split('?')[0]}")
    return url


def _video_url(body):
    """Return the first video in a finished task's results, with its path percent-encoded.

    A zipped result is the fallback; save_video unpacks it.
    """
    for wanted in (VIDEO_TYPES, ("zip",)):
        for item in body.get("results") or []:
            url = item.get("url") or ""
            parts = urlsplit(url)
            ext = os.path.splitext(parts.path)[1][1:].lower()
            kind = (item.get("outputType") or "").lower()
            if url and (ext in wanted or kind in wanted):
                # Output names can be non-ASCII; "%" stays safe so an encoded path isn't re-encoded.
                return urlunsplit(parts._replace(path=quote(parts.path, safe="/%")))
    print(f"RunningHub returned no video: {json.dumps(body, ensure_ascii=False)[:500]}")
    return None
