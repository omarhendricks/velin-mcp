"""VELIN Python Examples — Midjourney v9 Stable, Nano Banana 3, Seedance 2.6, Kling 4.5, Suno V6.1, Tripo3D.

Usage:
  export VELIN_API_KEY="vlk_YOUR_KEY"
  python examples/python/velin_quickstart.py
"""
from __future__ import annotations

import os
import time
import requests

API_BASE = "https://velin.72agi.com"
API_KEY = os.environ.get("VELIN_API_KEY", "vlk_YOUR_KEY")
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


def poll_job(job_id: str, interval: float = 4.0, timeout: float = 300.0) -> dict:
    deadline = time.time() + timeout
    while time.time() < deadline:
        res = requests.get(f"{API_BASE}/api/jobs/{job_id}", headers=HEADERS, timeout=30).json()
        status = res.get("status")
        if status in ("done", "succeeded", "failed"):
            return res
        time.sleep(interval)
    raise TimeoutError(f"Job {job_id} did not finish within {timeout}s")


def generate_midjourney_v9(prompt: str, resolution: str = "1K", aspect_ratio: str = "16:9") -> dict:
    """Midjourney v9 Stable (midjourney-v9-gugu): 4 images per run, ¥0.60 (~$0.09) 1K / ¥0.72 (~$0.107) 2K HD."""
    job = requests.post(
        f"{API_BASE}/api/generate",
        headers=HEADERS,
        json={
            "model": "midjourney-v9-gugu",
            "prompt": prompt,
            "resolution": resolution,
            "aspect_ratio": aspect_ratio,
        },
        timeout=30,
    ).json()
    return poll_job(job["id"])


def generate_seedance_video(prompt: str, resolution: str = "1080p", duration: int = 10) -> dict:
    """Seedance 2.6 Full (seedance-2.6-full): 4–30s with native audio, flat per-video billing."""
    job = requests.post(
        f"{API_BASE}/api/generate",
        headers=HEADERS,
        json={
            "model": "seedance-2.6-full",
            "prompt": prompt,
            "resolution": resolution,
            "aspect_ratio": "16:9",
            "duration": duration,
        },
        timeout=30,
    ).json()
    return poll_job(job["id"], interval=6.0, timeout=600.0)


def generate_kling_video(prompt: str, duration: int = 15, image_urls: list[str] | None = None) -> dict:
    """Kling 4.5 (kling-4.5): 1080p, 3–45s, flat ¥7.90 (~$1.18) per video."""
    payload = {
        "model": "kling-4.5",
        "prompt": prompt,
        "resolution": "1080p",
        "aspect_ratio": "16:9",
        "duration": duration,
    }
    if image_urls:
        payload["image_urls"] = image_urls
    job = requests.post(f"{API_BASE}/api/generate", headers=HEADERS, json=payload, timeout=30).json()
    return poll_job(job["id"], interval=6.0, timeout=600.0)


def generate_suno_music(prompt: str, model: str = "suno-v6.1", instrumental: bool = False) -> dict:
    """Suno V6.1 / Google Lyria 4 via REST POST /api/music (2 tracks per Suno run, from ~$0.09)."""
    task = requests.post(
        f"{API_BASE}/api/music",
        headers=HEADERS,
        json={
            "model": model,
            "prompt": prompt,
            "instrumental": instrumental,
            "custom_mode": False,
        },
        timeout=30,
    ).json()
    task_id = task["task_id"]
    while True:
        res = requests.get(f"{API_BASE}/api/music/{task_id}", headers=HEADERS, timeout=30).json()
        if res.get("status") in ("done", "succeeded", "failed"):
            return res
        time.sleep(5)


def generate_tripo3d_glb(image_urls: list[str], tier: str = "standard", model: str = "tp1-tripo3d-v3.1") -> dict:
    """Tripo3D Economy TP1 (from ~$0.30/GLB): 1–4 multi-view images -> .glb mesh."""
    job = requests.post(
        f"{API_BASE}/api/generate",
        headers=HEADERS,
        json={
            "model": model,
            "tier": tier,
            "image_urls": image_urls,
        },
        timeout=30,
    ).json()
    return poll_job(job["id"], interval=5.0, timeout=300.0)


if __name__ == "__main__":
    print("Set VELIN_API_KEY and call any helper above, e.g. generate_midjourney_v9('editorial coffee poster').")
