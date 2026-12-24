// VELIN Node.js quickstart (Node 18+ built-in fetch, zero dependencies)
// Usage: VELIN_API_KEY=vlk_YOUR_KEY node examples/node/generate.mjs

const API = "https://velin.72agi.com";
const KEY = process.env.VELIN_API_KEY || "vlk_YOUR_KEY";
const HEADERS = {
  Authorization: `Bearer ${KEY}`,
  "Content-Type": "application/json",
};

async function generate({ model = "midjourney-v9-gugu", prompt, resolution = "1K", aspect_ratio = "16:9" }) {
  const submit = await fetch(`${API}/api/generate`, {
    method: "POST",
    headers: HEADERS,
    body: JSON.stringify({ model, prompt, resolution, aspect_ratio }),
  });
  const job = await submit.json();
  if (!job.id) throw new Error(`Submit failed: ${JSON.stringify(job)}`);

  while (true) {
    await new Promise((r) => setTimeout(r, 4000));
    const poll = await fetch(`${API}/api/jobs/${job.id}`, { headers: HEADERS });
    const data = await poll.json();
    if (["done", "succeeded", "failed"].includes(data.status)) return data;
  }
}

if (KEY === "vlk_YOUR_KEY") {
  console.log("Set VELIN_API_KEY=vlk_... to run a live generation.");
} else {
  const result = await generate({
    model: "midjourney-v9-gugu",
    prompt: "Cinematic editorial shot of a watchmaker at a sunlit wooden workbench --raw --s 200",
    resolution: "1K",
    aspect_ratio: "16:9",
  });
  console.log(JSON.stringify(result, null, 2));
}
