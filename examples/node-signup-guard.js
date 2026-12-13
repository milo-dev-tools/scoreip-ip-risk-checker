// Express-style signup guard using ScoreIP IP risk scoring.
// Docs: https://www.scoreip.net/developers/
// Env: IP_API_KEY
export async function ipRiskGuard(req, res, next) {
  const ip = req.headers["x-forwarded-for"]?.split(",")[0]?.trim() || req.ip;
  try {
    const r = await fetch(
      `https://www.scoreip.net/api/analyze?ip=${encodeURIComponent(ip)}`,
      { headers: { "X-API-Key": process.env.IP_API_KEY }, signal: AbortSignal.timeout(30000) }
    );
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    const [item] = await r.json(); // response is a JSON array, even for one IP
    if (item?.error) throw new Error(item.error);
    const score = item.score;
    req.ipRisk = { score, item };
    if (score >= 85) return res.status(403).json({ error: "signup denied" });
    if (score >= 60) req.limitCredits = true;       // reduced free credits
    if (score >= 30) req.requireChallenge = true;   // extra verification
  } catch { /* fail open in shadow mode; log for review */ }
  next();
}
