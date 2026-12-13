// Express-style signup guard using ScoreIP IP risk scoring.
// Env: SCOREIP_API_KEY, SCOREIP_API_BASE, SCOREIP_API_PATH
export async function ipRiskGuard(req, res, next) {
  const ip = req.headers["x-forwarded-for"]?.split(",")[0]?.trim() || req.ip;
  const base = (process.env.SCOREIP_API_BASE || "https://www.scoreip.net").replace(/\/$/, "");
  const path = process.env.SCOREIP_API_PATH || "/api/analyze";
  try {
    const r = await fetch(`${base}${path}?ip=${encodeURIComponent(ip)}`, {
      headers: { "X-API-Key": `${process.env.SCOREIP_API_KEY}` },
    });
    const data = await r.json();
    const score = data.fraud_score ?? data.risk_score ?? data.score ?? 0;
    req.ipRisk = { score, data };
    if (score >= 85) return res.status(403).json({ error: "signup denied" });
    if (score >= 60) req.limitCredits = true;       // reduced free credits
    if (score >= 30) req.requireChallenge = true;   // extra verification
  } catch { /* fail open in shadow mode; log for review */ }
  next();
}
