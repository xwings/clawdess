"""RunningHub MiniMax H3 video provider (OpenAPI v2).

Runs the app with one reference image and a custom prompt, then polls the
task and returns the first video result URL. Local images, including the
previous part's last frame, are uploaded first.

Docs: https://www.runninghub.ai/comfy/call-api/api-detail/2131456911152250881?apiType=4
"""

import json
import mimetypes
import os
import time
import uuid
from urllib.parse import quote, urlsplit, urlunsplit

from common import api_post, local_path

API = "https://www.runninghub.ai/openapi/v2"
APP_ID = "2131456911152250881"

VIDEO_TYPES = ("mp4", "mov", "m4v", "webm", "mkv")


def generate(api_key, prompt, image_url):
    """Run the app on *image_url* (URL or local file) with *prompt*; return the result video URL."""
    if not image_url.startswith(("http://", "https://")):
        image_url = _upload(api_key, local_path(image_url))
        if not image_url:
            return None

    payload = {
        "nodeInfoList": [
            {"nodeId": "438", "fieldName": "image", "fieldValue": image_url},
            # Clear unused references so the app doesn't include its sample images or audio.
            {"nodeId": "435", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "437", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "439", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "431", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "429", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "841", "fieldName": "audio", "fieldValue": "None"},
            {"nodeId": "842", "fieldName": "audio", "fieldValue": "None"},
            {"nodeId": "456", "fieldName": "text", "fieldValue": prompt},
            {"nodeId": "824", "fieldName": "value", "fieldValue": "true"},  # Prompt optimization
            {"nodeId": "462", "fieldName": "megapixels", "fieldValue": "0.4"},
            {"nodeId": "462", "fieldName": "aspect_ratio", "fieldValue": "9:16 (Portrait Widescreen)"},
            # Seconds per CLI prompt. Scripts in references/video.md are written to this length.
            {"nodeId": "804", "fieldName": "value", "fieldValue": "30"},
            {"nodeId": "813", "fieldName": "lora_name", "fieldValue": "MysticXXX-ref2va-V4.safetensors"},
            {"nodeId": "813", "fieldName": "strength_model", "fieldValue": "0.4000000000000001"},
            {"nodeId": "817", "fieldName": "lora_name", "fieldValue": "HMNSFW-AIO-V2.5.safetensors"},
            {"nodeId": "817", "fieldName": "strength_model", "fieldValue": "0.5000000000000001"},
            {"nodeId": "815", "fieldName": "lora_name", "fieldValue": "H3_Motion_BoosterV2.safetensors"},
            {"nodeId": "815", "fieldName": "strength_model", "fieldValue": "0.6000000000000001"},
            {"nodeId": "816", "fieldName": "text", "fieldValue": "dynv2,"},
            {"nodeId": "894", "fieldName": "value", "fieldValue": "true"},  # MP4 output
            {"nodeId": "899", "fieldName": "lora_name", "fieldValue": "H3_Motion_BoosterV2.safetensors"},
            {"nodeId": "899", "fieldName": "strength_model", "fieldValue": "0"},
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
