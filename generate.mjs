// VELIN Node.js quickstart (Node 18+ built-in fetch, zero dependencies)
// Standard contract: POST /api/generate -> HTTP 202 { id } -> GET /api/task/{id} -> read .url
// Offline Python starter: https://velin.72agi.com/api/midjourney.html#v9-python
// Usage:
//   node generate.mjs                       # Offline preview (default, no charge)
//   VELIN_API_KEY=vlk_... node generate.mjs --paid

const API = "https://velin.72agi.com";
const PAID = process.argv.includes("--paid");

const DEFAULT_PAYLOAD = {
  model: "midjourney-v9", // Standard 4-image grid: 1K ¥0.60, 2K ¥0.72
  prompt: "A glass cabin on a rocky coast at blue hour",
  size: "16:9",
  resolution: "1K",
  mj_raw: true,
  mj_exp: 25,
};

async function generate(payload, apiKey) {
  const headers = {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  };
  const submit = await fetch(`${API}/api/generate`, {
    method: "POST",
    headers,
    body: JSON.stringify(payload),
  });
  if (submit.status !== 202) {
    throw new Error(`Expected HTTP 202, got ${submit.status}: ${await submit.text()}`);
  }
  const job = await submit.json();
  if (!job.id || !/^[A-Za-z0-9_-]{1,160}$/.test(String(job.id))) {
    throw new Error(`Missing or invalid task ID: ${JSON.stringify(job)}`);
  }

  for (let i = 0; i < 120; i++) {
    await new Promise((r) => setTimeout(r, 5000));
    const poll = await fetch(`${API}/api/task/${job.id}`, {
      headers: { Authorization: `Bearer ${apiKey}` },
    });
    if (!poll.ok) throw new Error(`Poll HTTP ${poll.status}`);
    const data = await poll.json();
    if (data.status === "succeeded") {
      const url = String(data.url || "");
      return {
        ...data,
        url: url.startsWith("/outputs/") ? `${API}${url}` : url,
      };
    }
    if (["failed", "expired"].includes(data.status)) {
      throw new Error(`Task ${job.id} ${data.status} (failed runs refund $0): ${data.error || ""}`);
    }
  }
  throw new Error(`Timed out polling GET ${API}/api/task/${job.id}`);
}

if (!PAID) {
  console.log("Offline preview (no network call, no charge).");
  console.log(`POST ${API}/api/generate (expect HTTP 202 -> save id)`);
  console.log(JSON.stringify(DEFAULT_PAYLOAD, null, 2));
  console.log(`Poll: GET ${API}/api/task/{id} -> read .url when status === "succeeded"`);
} else {
  const key = (process.env.VELIN_API_KEY || "").trim();
  if (!key) throw new Error("Set VELIN_API_KEY=vlk_... before using --paid");
  const result = await generate(DEFAULT_PAYLOAD, key);
  console.log(JSON.stringify(result, null, 2));
}
