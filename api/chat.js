// Vercel serverless proxy: keeps the Gemini key on the server, never in the browser.
module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).json({ error: "POST only" });
  const key = process.env.GEMINI_API_KEY;
  if (!key) return res.status(500).json({ error: "GEMINI_API_KEY is not set" });
  const model = process.env.GEMINI_MODEL || "gemini-2.5-flash";
  const { system, contents, tools } = req.body || {};
  if (!Array.isArray(contents) || JSON.stringify(req.body).length > 120000) return res.status(400).json({ error: "bad request" });
  try {
    const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
      method: "POST",
      headers: { "Content-Type": "application/json", "x-goog-api-key": key },
      body: JSON.stringify({ systemInstruction: { parts: [{ text: system || "" }] }, contents, tools, generationConfig: { temperature: 0.2 } })
    });
    res.status(r.status).json(await r.json());
  } catch (e) { res.status(502).json({ error: String(e) }); }
};
