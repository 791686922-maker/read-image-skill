---
name: read-image
description: Use when the user asks Claude Code to read, analyze, describe, OCR, inspect, or understand a local image or screenshot, especially when the active chat model cannot accept image input directly.
---

# Read Image

## Overview

Use this skill to convert a local image into text context through a MiMo vision model, then pass that text to the main reasoning model. Keep the workflow simple: read one image, produce a concise but useful Markdown description, then continue the user's task from that text.

## Workflow

1. Identify the local image path from the user message or attached file context.
2. Run `scripts/read_image_mimo.py` with the image path.
3. Paste the script output into your reasoning context before answering the user.
4. If the user asks follow-up questions about the same image, reuse the extracted text unless the image changed.

## Command

```bash
python scripts/read_image_mimo.py "/path/to/screenshot.png"
```

> **Note**: The script requires Python 3.9+ and uses ONLY the standard library (no pip install needed).

## Required Environment

Set these environment variables in Claude Code's `settings.json` or system environment. **Never hardcode API keys into skill files, project files, or chat output.**

```json
{
  "env": {
    "MIMO_API_KEY": "sk-your-api-key",
    "MIMO_BASE_URL": "https://api.xiaomimimo.com/v1",
    "MIMO_VISION_MODEL": "mimo-v2-omni"
  }
}
```

`MIMO_BASE_URL` and `MIMO_VISION_MODEL` can be changed to use any OpenAI-compatible vision model endpoint.

## Output Standard

Ask the vision model for:

- Overall image summary.
- Visible text or OCR result.
- Important UI elements, code, errors, tables, or charts.
- If it is a UI screenshot, list relevant buttons, fields, states, and warnings.
- Any uncertainty, but do not over-explain.

## Common Mistakes

- Do not send raw screenshots to a text-only model and expect it to infer image contents.
- Do not hardcode API keys.
- Do not create extra documentation for one-off image reads.
- Do not rerun vision extraction repeatedly when the existing extracted text already answers the follow-up.
