# VELIN MCP & Multimodal AI Media API

[![Live API](https://img.shields.io/badge/API-velin.72agi.com-e6f64b?style=flat-square&labelColor=1d1d1b)](https://velin.72agi.com/)
[![MCP](https://img.shields.io/badge/Protocol-Streamable%20HTTP%20MCP-1d1d1b?style=flat-square)](https://velin.72agi.com/api/openclaw.html)
[![Models](https://img.shields.io/badge/Live%20Models-80%2B-22c55e?style=flat-square&labelColor=1d1d1b)](https://velin.72agi.com/models.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

One Bearer API key (`vlk_...`) + one **Streamable HTTP MCP server** for **80+ live AI image, video, 3D, and music models** — including **Midjourney v9 (`midjourney-v9`)**, **Nano Banana 3**, **GPT Image 2.6**, **Seedance 2.6**, **Kling 4.5**, **MiniMax H3 (`minimax-h3-ref`)**, **Wan 3**, **Suno V6.1**, **Google Lyria 4**, and **Tripo3D**.

- **Flat-rate pricing** — standard **Midjourney v9** 4-image grid: **1K `¥0.60`** / **2K `¥0.72`**; **MiniMax H3 reference 720p** clip: **`¥0.50`**.
- **Async REST contract** — `POST /api/generate` → save `id` from **`HTTP 202`** → poll `GET /api/task/{id}` → read `url` on `"succeeded"`.
- **Offline Python starter** — preview the payload locally with zero API key or charge: [velin.72agi.com/api/midjourney.html#v9-python](https://velin.72agi.com/api/midjourney.html#v9-python).
- **$0 failed-run refunds** — failed or timed-out upstream jobs are refunded automatically.
- **Pay-as-you-go** — no monthly subscriptions; top up from **$5** (Card / Apple Pay / Alipay) or **2 USDT** at [VELIN Billing](https://velin.72agi.com/billing.html?lang=en). Credits never expire.

---

## 1. Quick MCP Setup (Claude Code, Cursor, OpenClaw)

Connect directly to VELIN's Streamable HTTP MCP endpoint (`https://velin.72agi.com/mcp`) with zero local server installation:

### Claude Code
```bash
claude mcp add --transport http velin https://velin.72agi.com/mcp \
  --header "Authorization: Bearer vlk_YOUR_API_KEY"
```

### Cursor / OpenClaw / Windsurf (`mcp.json`)
See [`claude-code-mcp.json`](claude-code-mcp.json) and [`cursor-mcp.json`](cursor-mcp.json):
```json
{
  "mcpServers": {
    "velin": {
      "url": "https://velin.72agi.com/mcp",
      "headers": {
        "Authorization": "Bearer vlk_YOUR_API_KEY"
      }
    }
  }
}
```
Full agent guides: [OpenClaw MCP](https://velin.72agi.com/api/openclaw.html) · [Claude Code MCP](https://velin.72agi.com/api/claude-code.html) · [Cursor / Codex](https://velin.72agi.com/api/cursor.html) · [n8n V9 → H3 Template](https://velin.72agi.com/api/n8n-ai-video-midjourney-template.html) · [SillyTavern](https://velin.72agi.com/api/sillytavern.html)

---

## 2. Live Pricing Highlights

| Category | Model | Public API ID | Flat / Unit Price | Docs |
| :--- | :--- | :--- | :--- | :--- |
| **Midjourney v9** | **Midjourney v9** (4-image grid, 1K / 2K HD) | `midjourney-v9` | **1K `¥0.60`** / **2K `¥0.72`** per 4 imgs | [Midjourney v9 API](https://velin.72agi.com/api/midjourney.html) |
| **MiniMax H3 Ref** | **MiniMax H3** (`720p`, multipart `refs`) | `minimax-h3-ref` | **`¥0.50`** / 720p clip | [Official n8n Template](https://velin.72agi.com/api/n8n-ai-video-midjourney-template.html) |
| **Batch Image (1K–4K)** | **Image 2.5 Special** (14 refs) | `image2.5-mid` | **`$0.010`** (`¥0.07`) — `$10 / 1,000 imgs` | [Cheapest Image API](https://velin.72agi.com/api/cheap-ai-image-api.html) |
| **Flagship Image (1K–8K)** | **Nano Banana 3** | `nano-banana-3` | **`¥0.25`** flat 1K–8K | [Nano Banana Docs](https://velin.72agi.com/api/nano-banana.html) |
| **Image / GIF / SVG** | **GPT Image 2.6 HD** | `gpt-image-2.6-flare-hd` | **`¥0.15`** flat 1K–4K | [GPT Image 2.6 Docs](https://velin.72agi.com/api/gpt-image-26.html) |
| **Video (Native Audio)** | **Seedance 2.6** (4–30s, 30 refs) | `seedance-2.6-full` | **`¥7.00`** 720p / **`¥9.00`** 1080p flat | [Seedance 2.6 API](https://velin.72agi.com/api/seedance-api.html) |
| **Video (Long 4–45s)** | **Kling 4.5** (first/last frame) | `kling-4.5-cy` | **`¥5.00`** (480p flat) | [Kling 4.5 API](https://velin.72agi.com/api/kling-api.html) |
| **AI Music (2 Tracks)** | **Suno V6.1 & Google Lyria 4** | `suno-v6.1` / `lyria-4` | From **`¥0.60`** (Suno) | [Suno & Music API](https://velin.72agi.com/api/suno-api.html) |
| **Image-to-3D (GLB)** | **Tripo3D v3.1 / P2 Quad** | `tp1-tripo3d-v3.1` | Up to 4 views → GLB | [Tripo3D API](https://velin.72agi.com/api/tripo3d-api.html) |

*Verify live model IDs and prices anytime via `GET https://velin.72agi.com/api/models?type=all`.*

---

## 3. Drop-In OpenAI SDK Example

Full script: [`openai_sdk_dropin.py`](openai_sdk_dropin.py)

```python
from openai import OpenAI

client = OpenAI(
    api_key="vlk_YOUR_API_KEY",
    base_url="https://velin.72agi.com/v1",
)

res = client.images.generate(
    model="image2.5-mid",
    prompt="Minimalist matte ceramic coffee mug on warm oak table, soft studio light",
    size="1024x1024",
)
print(res.data[0].url)
```

---

## 4. Included Examples (Offline Preview Safe)

| File | Description |
| :--- | :--- |
| [`claude-code-mcp.json`](claude-code-mcp.json) | Streamable HTTP MCP config for Claude Code |
| [`cursor-mcp.json`](cursor-mcp.json) | MCP config for Cursor / OpenClaw / Windsurf |
| [`velin_quickstart.py`](velin_quickstart.py) | Async REST helpers (`POST /api/generate` → `HTTP 202` `id` → `GET /api/task/{id}` → `url`) including `midjourney-v9` & `minimax-h3-ref` (`720p`, multipart `refs`). Defaults to offline preview. |
| [`openai_sdk_dropin.py`](openai_sdk_dropin.py) | 2-line OpenAI SDK drop-in migration |
| [`generate.mjs`](generate.mjs) | Zero-dependency Node.js 18+ async generator (`midjourney-v9`, `HTTP 202`, `/api/task/{id}`, `url`). Defaults to offline preview. |
| [`velin-batch-workflow.json`](velin-batch-workflow.json) | Importable n8n batch workflow using `GET /api/task/{{ $json.id }}` |

---

## 5. Authoritative Links & Support

- **Midjourney V9 Tutorial**: https://velin.72agi.com/api/midjourney-v9-tutorial.html
- **Midjourney V9 API & Offline Python Starter**: https://velin.72agi.com/api/midjourney.html#v9-python
- **Official n8n V9 → MiniMax H3 Template**: https://velin.72agi.com/api/n8n-ai-video-midjourney-template.html
- **Web Studio**: https://velin.72agi.com/
- **API Docs Hub**: https://velin.72agi.com/api/
- **Live Model Catalog (JSON)**: `GET https://velin.72agi.com/api/models?type=all`
- **Support / Custom Rate Limits**: `support@72agi.com` or Telegram [@ayan8866e](https://t.me/ayan8866e)
