#!/usr/bin/env python3
"""Read a local image with a MiMo OpenAI-compatible vision model."""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path


DEFAULT_BASE_URL = "https://api.xiaomimimo.com/v1"
DEFAULT_MODEL = "mimo-v2-omni"
DEFAULT_PROMPT = """Read this image for a text-only reasoning model.

Return concise Markdown with these sections:
1. Overall summary
2. Visible text / OCR
3. Important UI elements, code, errors, tables, or charts
4. Practical notes for the next reasoning step

If uncertain, say what is uncertain. Do not invent details."""


def image_to_data_url(path: Path) -> str:
    mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def build_payload(image_path: Path, prompt: str, model: str, max_tokens: int) -> dict:
    return {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": image_to_data_url(image_path)}},
                ],
            }
        ],
        "max_tokens": max_tokens,
        "temperature": 0.1,
    }


def call_mimo(payload: dict, api_key: str, base_url: str, timeout: int) -> str:
    url = base_url.rstrip("/") + "/chat/completions"
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"MiMo API HTTP {exc.code}: {error_body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"MiMo API request failed: {exc.reason}") from exc

    try:
        return body["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError(f"Unexpected MiMo API response: {json.dumps(body, ensure_ascii=False)}") from exc


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Read a local image using MiMo vision.")
    parser.add_argument("image", help="Path to a local png/jpg/jpeg/webp/gif image")
    parser.add_argument("--prompt", default=DEFAULT_PROMPT, help="Prompt sent with the image")
    parser.add_argument("--model", default=os.getenv("MIMO_VISION_MODEL", DEFAULT_MODEL))
    parser.add_argument("--base-url", default=os.getenv("MIMO_BASE_URL", DEFAULT_BASE_URL))
    parser.add_argument("--max-tokens", type=int, default=1200)
    parser.add_argument("--timeout", type=int, default=60)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    api_key = os.getenv("MIMO_API_KEY")
    if not api_key:
        print("Missing MIMO_API_KEY. Set it as an environment variable.", file=sys.stderr)
        return 2

    image_path = Path(args.image).expanduser().resolve()
    if not image_path.is_file():
        print(f"Image not found: {image_path}", file=sys.stderr)
        return 2

    payload = build_payload(image_path, args.prompt, args.model, args.max_tokens)
    try:
        result = call_mimo(payload, api_key, args.base_url, args.timeout)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(result.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
