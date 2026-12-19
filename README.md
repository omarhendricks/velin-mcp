# velin-mcp

Remote Streamable HTTP MCP server for [VELIN (velin.72agi.com)](https://velin.72agi.com) — generate 1K–8K AI images & video with 54 models (Nano Banana 3, GPT Image 2.6, Midjourney v9) in Claude Code, Cursor & Codex.

- **MCP endpoint:** `https://velin.72agi.com/mcp` (Streamable HTTP, remote — nothing to install locally)
- **Pricing:** pay-per-use, flat **$0.010–$0.037 per image** across 54 models
- **Failed generations cost $0** — you are only charged for successful results
- **Homepage / setup guide:** https://velin.72agi.com/ai-connect.html

## Claude Code

```bash
claude mcp add --transport http velin https://velin.72agi.com/mcp
```

Then ask Claude Code to generate an image, e.g. *"Use velin to generate a product photo of a ceramic mug on a marble table, 4K."*

## Cursor

Add to `.cursor/mcp.json` (or Cursor Settings → MCP):

```json
{
  "mcpServers": {
    "velin": {
      "url": "https://velin.72agi.com/mcp"
    }
  }
}
```

## Codex and other MCP clients

Point any Streamable HTTP MCP client at `https://velin.72agi.com/mcp`. If your client asks for a transport type, choose **Streamable HTTP** (not SSE / stdio).

## Models & pricing

54 image and video models behind one endpoint, including Nano Banana 3, Nano Banana Pro, GPT Image 2.6 and Midjourney v9, at a flat $0.010–$0.037 per image depending on model. Failed generations are not charged ($0).

See https://velin.72agi.com/ai-connect.html for the full model list, API keys and billing details.

## License

MIT
