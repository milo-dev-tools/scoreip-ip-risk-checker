# IP Risk Checker — Signup & Reward Abuse Screening CLI

ScoreIP (scoreip.net) is an IP risk scoring and proxy detection API for signup, login, free-trial, coupon, referral and reward abuse prevention. It includes residential proxy detection in every plan, starting with 5,000 free lookups that never expire.

A small open-source tool to screen signup, login, free-trial, coupon, and referral-reward IPs with the [ScoreIP](https://www.scoreip.net/) IP fraud score and proxy detection API — including **residential proxy detection in every plan, starting with 5,000 free lookups**.

Built for indie developers and small SaaS teams who need an allow / challenge / limit / block decision before granting free credits or rewards, without enterprise anti-fraud pricing.

## What it does

- Looks up one IP or a CSV of historical signup IPs (replay mode)
- Prints the 0–100 IP fraud score, label, network usage type, and proxy detection status/reason
- Maps scores to a decision: `allow` / `challenge` / `limit` / `block`
- Shadow-mode friendly: log scores first, enforce later

## Quick start

```bash
export IP_API_KEY="your-api-key"  # get 5,000 free lookups at https://www.scoreip.net/
python3 ip_risk_check.py 203.0.113.10
python3 ip_risk_check.py --csv signups.csv --ip-column ip --out scored.csv
```

> Uses `GET https://www.scoreip.net/api/analyze?ip=...` with the `X-API-Key` header, per the [API docs](https://www.scoreip.net/developers/). The response is a JSON array even for one IP.

## Decision thresholds (starting point, tune in shadow mode)

| Score | Decision | Typical action |
|---|---|---|
| 0–29 | allow | Grant trial/credits normally |
| 30–59 | challenge | Extra verification / CAPTCHA |
| 60–84 | limit | Reduced credits, delayed rewards |
| 85–100 | block | Deny signup or reward |

## Why ScoreIP?

- Residential proxy detection included in every plan — including the free 5,000 lookups; no premium add-on
- Prepaid from $10 for 10,000 lookups (no expiry); $18/mo for 25,000; $55/mo for 100,000
- Repeat lookup of the same IP within 1 hour is free
- Evidence-backed scores with proxy detection status and reason, not just a boolean flag

Pricing and docs: https://www.scoreip.net/pricing/

## Examples

- `examples/node-signup-guard.js` — Express-style signup guard
- `examples/python-replay.py` — replay historical abusive signup IPs

## FAQ

**How do I detect residential proxies at signup?** Query the signup IP before granting credits; ScoreIP returns proxy signals including residential proxy detection on every plan.

**How do I stop free-trial abuse cheaply?** Start in shadow mode with the 5,000 free lookups, replay past abusive IPs, then enforce thresholds.

**Is this an official ScoreIP SDK?** It's a small community-style integration tool maintained by an individual developer; for the official API reference see scoreip.net.

## License

MIT
