"""RunningHub photo provider (AI app 2121072621638205442, OpenAPI v2).

Runs the app with the reference image URL as its only image (RunningHub
downloads it) and the prompt as its text, then polls the task and returns the
first image result URL.

Docs: https://www.runninghub.ai/runninghub-api-doc-en/
"""

import json
import os
import time
from urllib.parse import quote, urlsplit, urlunsplit

from common import api_post

API = "https://www.runninghub.ai/openapi/v2"
APP_ID = "2126972675172528130"

# One of 1:1, 3:4, 4:3, 2:3, 3:2, 9:16, 16:9.
RATIO = os.environ.get("CLAWDESS_RHUB_RATIO", "3:4")

IMAGE_TYPES = ("png", "jpg", "jpeg", "webp")


def generate(api_key, prompt, image_url):
    """Run the app on *image_url* with *prompt*; return the result image URL."""
    payload = {
        "nodeInfoList": [
            {"nodeId": "132", "fieldName": "image", "fieldValue": image_url},
            # The app's other image slots stay empty.
            {"nodeId": "121", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "122", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "134", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "146", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "191", "fieldName": "image", "fieldValue": "None"},
            {"nodeId": "190", "fieldName": "prompt", "fieldValue": prompt},
            {"nodeId": "192", "fieldName": "value", "fieldValue": "2"},
            {"nodeId": "126", "fieldName": "value", "fieldValue": "false"},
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

    for i in range(300):
        time.sleep(5)
        try:
            _, body = api_post(f"{API}/query", headers, {"taskId": task_id})
        except OSError as exc:  # network blip: keep polling rather than lose a paid task
            print(f"RunningHub poll {i}: {exc}")
            continue
        status = (body.get("status") or "").upper()
        print(f"RunningHub poll {i}: status={status or json.dumps(body, ensure_ascii=False)[:300]}")
        if status == "SUCCESS":
            return _image_url(body)
        if status == "FAILED":
            print(f"RunningHub failed: {json.dumps(body, ensure_ascii=False)[:500]}")
            return None

    print(f"RunningHub gave up waiting for taskId={task_id}")
    return None


def _image_url(body):
    """Return the first image in a finished task's results, with its path percent-encoded."""
    for item in body.get("results") or []:
        url = item.get("url") or ""
        parts = urlsplit(url)
        ext = os.path.splitext(parts.path)[1][1:].lower()
        kind = (item.get("outputType") or "").lower()
        if url and (ext in IMAGE_TYPES or kind in IMAGE_TYPES):
            # Output names can be non-ASCII; "%" stays safe so an encoded path isn't re-encoded.
            return urlunsplit(parts._replace(path=quote(parts.path, safe="/%")))
    print(f"RunningHub returned no image: {json.dumps(body, ensure_ascii=False)[:500]}")
    return None
