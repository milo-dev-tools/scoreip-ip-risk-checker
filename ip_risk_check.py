#!/usr/bin/env python3
"""Screen signup/reward IPs with the ScoreIP IP fraud score API.

Docs: https://www.scoreip.net/developers/
  GET https://www.scoreip.net/api/analyze?ip=1.1.1.1
  Header: X-API-Key: <key>   (env IP_API_KEY)
  Response: JSON array, even for one IP; check item["error"] before item["score"].
"""
import argparse, csv, json, os, sys, urllib.parse, urllib.request

API_URL = "https://www.scoreip.net/api/analyze"

def decision(score):
    if score is None: return "unknown"
    if score < 30: return "allow"
    if score < 60: return "challenge"
    if score < 85: return "limit"
    return "block"

def lookup(ip):
    key = os.environ.get("IP_API_KEY") or os.environ.get("SCOREIP_API_KEY")
    if not key:
        sys.exit("Set IP_API_KEY (5,000 free lookups at https://www.scoreip.net/)")
    url = API_URL + "?" + urllib.parse.urlencode({"ip": ip})
    req = urllib.request.Request(url, headers={"X-API-Key": key})
    with urllib.request.urlopen(req, timeout=30) as r:
        items = json.load(r)
    if not isinstance(items, list) or not items:
        raise ValueError(f"Unexpected response: {items!r}")
    return items[0]

def summarize(item):
    if item.get("error"):
        return {"ip": item.get("ip"), "error": item["error"], "decision": "unknown"}
    score = item.get("score")
    basic = item.get("basic_info") or {}
    proxy = basic.get("proxy_detection") or {}
    return {
        "ip": item.get("ip"),
        "score": score,
        "decision": decision(score),
        "binary_label": item.get("binary_label"),
        "usage_type": basic.get("usage_type"),
        "proxy_status": proxy.get("status"),
        "proxy_reason": proxy.get("reason"),
    }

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
        w = csv.writer(out)
        w.writerow(["ip", "score", "decision", "binary_label", "usage_type", "proxy_status", "error"])
        for row in rows:
            s = summarize(lookup(row[a.ip_column].strip()))
            w.writerow([s.get("ip"), s.get("score"), s["decision"], s.get("binary_label"),
                        s.get("usage_type"), s.get("proxy_status"), s.get("error", "")])
    elif a.ip:
        print(json.dumps(summarize(lookup(a.ip)), indent=2))
    else:
        p.print_help()

if __name__ == "__main__":
    main()
