"""VELIN Python Async REST Helpers — midjourney-v9, minimax-h3-ref, Seedance, Kling, Suno, Tripo3D.

Standard async contract:
  POST /api/generate -> HTTP 202 {"id": ...} -> GET /api/task/{id} -> read "url" when status == "succeeded".

Offline starter (no key or charge): https://velin.72agi.com/api/midjourney.html#v9-python
Official tutorial: https://velin.72agi.com/api/midjourney-v9-tutorial.html
Official n8n template: https://velin.72agi.com/api/n8n-ai-video-midjourney-template.html

Usage:
  python velin_quickstart.py              # Offline preview (no network call, no charge)
"""
from __future__ import annotations

import json
import os
import re
import time

API_BASE = "https://velin.72agi.com"


def _headers(api_key: str, json_body: bool = False) -> dict[str, str]:
    h = {"Authorization": f"Bearer {api_key}"}
    if json_body:
        h["Content-Type"] = "application/json"
    return h


def _valid_id(job_id: str | int | None) -> bool:
    return bool(job_id is not None and re.fullmatch(r"[A-Za-z0-9_-]{1,160}", str(job_id)))


def poll_task(job_id: str, api_key: str | None = None, interval: float = 5.0, timeout: float = 600.0) -> dict:
    import requests

    if not _valid_id(job_id):
        raise ValueError(f"Invalid task ID: {job_id!r}")
    key = (api_key or os.environ["VELIN_API_KEY"]).strip()
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        resp = requests.get(f"{API_BASE}/api/task/{job_id}", headers=_headers(key), timeout=20)
        resp.raise_for_status()
        data = resp.json()
        status = data.get("status")
        if status == "succeeded":
            url = str(data.get("url") or "")
            if url.startswith("/outputs/") and ".." not in url and "\\" not in url:
                data["url"] = API_BASE + url
            return data
        if status in ("failed", "expired"):
            raise RuntimeError(f"Task {job_id} {status} (failed runs refund $0): {data.get('error')}")
        if status not in ("queued", "processing"):
            raise ValueError(f"Unexpected task status: {status!r}")
        time.sleep(interval)
    raise TimeoutError(f"Resume polling GET {API_BASE}/api/task/{job_id}")


def _submit_json(payload: dict, api_key: str | None = None) -> str:
    import requests

    key = (api_key or os.environ["VELIN_API_KEY"]).strip()
    resp = requests.post(f"{API_BASE}/api/generate", headers=_headers(key, json_body=True), json=payload, timeout=120)
    if resp.status_code != 202:
        raise RuntimeError(f"Expected HTTP 202, got HTTP {resp.status_code}: {resp.text[:300]}")
    job_id = str(resp.json().get("id") or "")
    if not _valid_id(job_id):
        raise RuntimeError(f"Missing or invalid task ID: {resp.text[:200]}")
    return job_id


def generate_midjourney_v9(prompt: str, resolution: str = "1K", size: str = "16:9", api_key: str | None = None) -> dict:
    """Midjourney v9 (midjourney-v9): 4-image grid, 1K ¥0.60 / 2K ¥0.72."""
    job_id = _submit_json(
        {
            "model": "midjourney-v9",
            "prompt": prompt,
            "resolution": resolution,
            "size": size,
            "mj_raw": True,
            "mj_exp": 25,
            "mj_stylize": 250,
        },
        api_key=api_key,
    )
    return poll_task(job_id, api_key=api_key, interval=5.0)


def generate_minimax_h3_ref(
    prompt: str,
    frame_image_path: str,
    ratio: str = "9:16",
    seconds: int = 10,
    api_key: str | None = None,
) -> dict:
    """MiniMax H3 reference video (minimax-h3-ref): 720p, multipart file field 'refs'."""
    import requests

    key = (api_key or os.environ["VELIN_API_KEY"]).strip()
    with open(frame_image_path, "rb") as fh:
        resp = requests.post(
            f"{API_BASE}/api/generate",
            headers=_headers(key),
            data={
                "model": "minimax-h3-ref",
                "prompt": prompt,
                "ratio": ratio,
                "resolution": "720p",
                "seconds": str(seconds),
            },
            files={"refs": (os.path.basename(frame_image_path), fh, "image/png")},
            timeout=120,
        )
    if resp.status_code != 202:
        raise RuntimeError(f"Expected HTTP 202, got HTTP {resp.status_code}: {resp.text[:300]}")
    job_id = str(resp.json().get("id") or "")
    return poll_task(job_id, api_key=key, interval=10.0)


def generate_seedance_video(prompt: str, resolution: str = "720p", duration: int = 10, api_key: str | None = None) -> dict:
    """Seedance 2.6 (seedance-2.6-full): 4–30s with native audio, flat per-video billing."""
    job_id = _submit_json(
        {
            "model": "seedance-2.6-full",
            "prompt": prompt,
            "resolution": resolution,
            "size": "16:9",
            "duration": duration,
        },
        api_key=api_key,
    )
    return poll_task(job_id, api_key=api_key, interval=6.0, timeout=600.0)


def generate_suno_music(prompt: str, model: str = "suno-v6.1", instrumental: bool = False, api_key: str | None = None) -> dict:
    """Suno V6.1 / Google Lyria 4 via REST POST /api/music (2 tracks per Suno run)."""
    import requests

    key = (api_key or os.environ["VELIN_API_KEY"]).strip()
    task = requests.post(
        f"{API_BASE}/api/music",
        headers=_headers(key, json_body=True),
        json={"model": model, "prompt": prompt, "instrumental": instrumental, "custom_mode": False},
        timeout=30,
    ).json()
    task_id = task["task_id"]
    while True:
        res = requests.get(f"{API_BASE}/api/music/{task_id}", headers=_headers(key), timeout=30).json()
        if res.get("status") in ("done", "succeeded", "failed"):
            return res
        time.sleep(5)


if __name__ == "__main__":
    print("Offline preview (no network call, no charge).")
    print(json.dumps({
        "submit": f"POST {API_BASE}/api/generate (expect HTTP 202 -> save id)",
        "midjourney_v9_payload": {
            "model": "midjourney-v9",
            "prompt": "A ceramic teapot on a walnut table by a window, morning light",
            "resolution": "1K",
            "size": "9:16",
            "mj_raw": True,
            "mj_exp": 25,
        },
        "midjourney_v9_grid_price_cny": {"1K": 0.60, "2K": 0.72},
        "minimax_h3_ref_multipart": {
            "model": "minimax-h3-ref",
            "resolution": "720p",
            "ratio": "9:16",
            "seconds": "10",
            "file_field": "refs=@frame.png",
        },
        "poll": f"GET {API_BASE}/api/task/{{id}} -> read .url when status == 'succeeded'",
        "offline_starter": "https://velin.72agi.com/api/midjourney.html#v9-python",
    }, ensure_ascii=False, indent=2))
