# VELIN MCP & Multimodal AI Media API

[![Live API](https://img.shields.io/badge/API-velin.72agi.com-e6f64b?style=flat-square&labelColor=1d1d1b)](https://velin.72agi.com/)
[![MCP](https://img.shields.io/badge/Protocol-Streamable%20HTTP%20MCP-1d1d1b?style=flat-square)](https://velin.72agi.com/api/openclaw.html)
[![Models](https://img.shields.io/badge/Live%20Models-80%2B-22c55e?style=flat-square&labelColor=1d1d1b)](https://velin.72agi.com/models.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-omarhendricks-velin-mcp-ca3e4942/badge.svg)](https://www.tensorblock.co/mcp/servers/github-omarhendricks-velin-mcp-ca3e4942)


One Bearer API key (`vlk_...`) + one **Streamable HTTP MCP server** for **80+ live AI image, video, 3D, and music models** — including **Midjourney v9 Stable**, **Nano Banana 3**, **GPT Image 2.6**, **Seedance 2.6**, **Kling 4.5**, **Wan 3**, **Suno V6.1**, **Google Lyria 4**, and **Tripo3D**.

- **Flat-rate pricing** — no token anxiety or per-second GPU surprises (4K batch images from **$0.010/image**, Midjourney v9 4-image grid from **$0.09**, Seedance/Kling flat per video).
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
See [`mcp/claude-code-mcp.json`](mcp/claude-code-mcp.json) and [`mcp/cursor-mcp.json`](mcp/cursor-mcp.json):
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
Full agent guides: [OpenClaw MCP](https://velin.72agi.com/api/openclaw.html) · [Claude Code MCP](https://velin.72agi.com/api/claude-code.html) · [Cursor / Codex](https://velin.72agi.com/api/cursor.html) · [n8n Workflow](https://velin.72agi.com/api/n8n.html) · [SillyTavern](https://velin.72agi.com/api/sillytavern.html)

---

## 2. Live Pricing Highlights (2026)

| Category | Model | API ID | Flat / Unit Price | Docs |
| :--- | :--- | :--- | :--- | :--- |
| **Batch Image (1K–4K)** | **Image 2.5 Special** (14 refs) | `image2.5-mid` | **$0.010** (¥0.07) — **$10 / 1,000 imgs** | [Cheapest Image API](https://velin.72agi.com/api/cheap-ai-image-api.html) |
| **Flagship Image (1K–8K)** | **Nano Banana 3** | `nano-banana-3` | **$0.037** (¥0.25) flat 1K–8K | [Nano Banana Docs](https://velin.72agi.com/api/nano-banana.html) |
| **Image / GIF / SVG** | **GPT Image 2.6 HD** | `gpt-image-2.6` | **$0.037** (¥0.25) flat | [GPT Image 2.6 Docs](https://velin.72agi.com/api/gpt-image-26.html) |
| **Midjourney v9** | **Midjourney v9 Stable** (4 imgs, 2K HD) | `midjourney-v9-gugu` | **$0.090** (1K) / **$0.107** (2K) / 4 imgs | [Midjourney v9 API](https://velin.72agi.com/api/midjourney.html) |
| **Video (Native Audio)** | **Seedance 2.6 Full** (4–30s, 30 refs) | `seedance-2.6-full` | **$1.04–$1.94** flat / video (720p–4K) | [Seedance 2.6 API](https://velin.72agi.com/api/seedance-api.html) |
| **Video (Long 1080p)** | **Kling 4.5** (3–45s, first/last frame) | `kling-4.5` | **$1.18** (¥7.90) flat / video | [Kling 4.5 API](https://velin.72agi.com/api/kling-api.html) |
| **Budget Video** | **Wan 3 / MiniMax Hailuo** | `wan-3-aquila` / `minimax-max` | **$0.007–$0.037 / sec** | [Wan 3 & Veo 3 Alt](https://velin.72agi.com/api/wan-3-api.html) |
| **AI Music (2 Tracks)** | **Suno V6.1 & Google Lyria 4** | `suno-v6.1` / `lyria-4` | **$0.09** (Suno) / **$0.19** (Lyria 4) | [Suno & Music API](https://velin.72agi.com/api/suno-api.html) |
| **Image-to-3D (GLB)** | **Tripo3D v3.1 / P2 Quad** | `tp1-tripo3d-v3.1` | **$0.30–$0.60** / GLB (up to 4 views) | [Tripo3D API](https://velin.72agi.com/api/tripo3d-api.html) |

Compare providers: [fal.ai & Replicate Alternative](https://velin.72agi.com/api/fal-ai-alternative.html) · [OpenAI vs VELIN](https://velin.72agi.com/api/compare-openai.html) · [Google vs VELIN](https://velin.72agi.com/api/compare-google.html) · [Cost Calculator](https://velin.72agi.com/api/calculator.html)

---

## 3. Drop-In OpenAI SDK Example ($10 per 1,000 4K Images)

Full script: [`examples/python/openai_sdk_dropin.py`](examples/python/openai_sdk_dropin.py)

```python
from openai import OpenAI

client = OpenAI(
    api_key="vlk_YOUR_API_KEY",
    base_url="https://velin.72agi.com/v1",
)

res = client.images.generate(
    model="image2.5-mid",  # $0.010 flat (1K/2K/4K), up to 14 reference images
    prompt="Minimalist matte ceramic coffee mug on warm oak table, soft studio light",
    size="1024x1024",
)
print(res.data[0].url)
```

---

## 4. Included Examples

| File | Description |
| :--- | :--- |
| [`mcp/claude-code-mcp.json`](mcp/claude-code-mcp.json) | Streamable HTTP MCP config for Claude Code |
| [`mcp/cursor-mcp.json`](mcp/cursor-mcp.json) | MCP config for Cursor / OpenClaw / Windsurf |
| [`examples/python/velin_quickstart.py`](examples/python/velin_quickstart.py) | Async REST helpers for Midjourney v9, Seedance 2.6, Kling 4.5, Suno V6.1, Tripo3D |
| [`examples/python/openai_sdk_dropin.py`](examples/python/openai_sdk_dropin.py) | 2-line OpenAI SDK drop-in migration |
| [`examples/node/generate.mjs`](examples/node/generate.mjs) | Zero-dependency Node.js 18+ async generator |
| [`examples/n8n/velin-batch-workflow.json`](examples/n8n/velin-batch-workflow.json) | Ready-to-import n8n batch image workflow |

---

## 5. Links & Support

- **Web Studio**: https://velin.72agi.com/
- **API Docs Hub**: https://velin.72agi.com/api/
- **Live Model Catalog (JSON)**: `GET https://velin.72agi.com/api/models?type=all`
- **Support / Custom Rate Limits**: `support@72agi.com` or Telegram [@ayan8866e](https://t.me/ayan8866e)
