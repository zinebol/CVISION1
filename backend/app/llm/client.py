import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
MODEL = os.getenv("NVIDIA_MODEL", "moonshotai/kimi-k3.1-pro")
BASE_URL = os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")


def generate_text(prompt: str, image_url: str | None = None) -> str:
    key = os.getenv("NVIDIA_API_KEY")
    if not key:
        raise ValueError("NVIDIA_API_KEY manquante dans backend/.env")
    content = [{"type": "text", "text": prompt}]
    if image_url:
        content.append({"type": "image_url", "image_url": {"url": image_url}})
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": content}],
        "max_tokens": 16384,
        "seed": 0,
        "stream": True,
        "reasoning_effort": "low",
    }
    headers = {"Authorization": f"Bearer {key}", "Accept": "text/event-stream"}
    parts = []
    with requests.post(
        BASE_URL.rstrip("/") + "/chat/completions",
        headers=headers, json=payload, stream=True, timeout=(10, 180),
    ) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            if not line.startswith(b"data:"):
                continue
            data = line[5:].strip()
            if data == b"[DONE]":
                break
            event = json.loads(data)
            if "error" in event:
                raise RuntimeError("Erreur du flux NVIDIA")
            for choice in event.get("choices", []):
                parts.append(choice.get("delta", {}).get("content") or "")
        else:
            raise RuntimeError("Flux NVIDIA interrompu")
    result = "".join(parts).strip()
    if not result:
        raise RuntimeError("Réponse NVIDIA vide")
    return result
