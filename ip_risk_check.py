#!/usr/bin/env python3
"""Screen signup/reward IPs with the ScoreIP IP fraud score API.

Config via env:
  SCOREIP_API_KEY     required
  SCOREIP_API_BASE    default https://www.scoreip.net
  SCOREIP_API_PATH    default /api/analyze (set per current API docs)
  SCOREIP_AUTH_HEADER default X-API-Key
"""
import argparse, csv, json, os, sys, urllib.request

def decision(score):
    if score is None: return "unknown"
    if score < 30: return "allow"
    if score < 60: return "challenge"
    if score < 85: return "limit"
    return "block"

def lookup(ip):
    base = os.environ.get("SCOREIP_API_BASE", "https://www.scoreip.net").rstrip("/")
    path = os.environ.get("SCOREIP_API_PATH", "/api/analyze")
    header = os.environ.get("SCOREIP_AUTH_HEADER", "X-API-Key")
    key = os.environ.get("SCOREIP_API_KEY")
    if not key:
        sys.exit("Set SCOREIP_API_KEY (5,000 free lookups at https://www.scoreip.net/)")
    req = urllib.request.Request(
        f"{base}{path}?ip={ip}",
        headers={header: f"{key}", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)

def score_of(data):
    for k in ("fraud_score", "risk_score", "score"):
        if isinstance(data.get(k), (int, float)):
            return data[k]
    return None

def main():
    p = argparse.ArgumentParser(description="IP risk checker (ScoreIP)")
    p.add_argument("ip", nargs="?", help="single IP to check")
    p.add_argument("--csv", help="CSV of historical signup IPs to replay")
    p.add_argument("--ip-column", default="ip")
    p.add_argument("--out", help="output CSV (with --csv)")
    a = p.parse_args()
    if a.csv:
        rows = list(csv.DictReader(open(a.csv, newline="")))
        out = open(a.out, "w", newline="") if a.out else sys.stdout
        w = csv.writer(out); w.writerow(["ip", "score", "decision"])
        for row in rows:
            ip = row[a.ip_column].strip()
            s = score_of(lookup(ip))
            w.writerow([ip, s, decision(s)])
    elif a.ip:
        data = lookup(a.ip)
        s = score_of(data)
        print(json.dumps({"ip": a.ip, "score": s, "decision": decision(s), "raw": data}, indent=2))
    else:
        p.print_help()

if __name__ == "__main__":
    main()
