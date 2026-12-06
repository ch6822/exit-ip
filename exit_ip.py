#!/usr/bin/env python3
"""exit-ip — check your current public IP exit info from the terminal.

Zero-dependency (Python standard library only). Queries the free
ip-api.com endpoint and prints your public IP address together with
its geolocation and ISP. Handy when you are on a VPN/proxy and want
to verify where your traffic actually exits.

Usage:
    python3 exit_ip.py            # human-readable output
    python3 exit_ip.py --json     # machine-readable JSON output
    python3 exit_ip.py --ip 1.2.3.4   # look up a specific IP instead
"""

import argparse
import json
import sys
import urllib.request

API_URL = "http://ip-api.com/json/{query}?fields=status,message,query,country,countryCode,regionName,city,timezone,isp,org,as"
FIELDS = [
    ("IP", "query"),
    ("Country", "country"),
    ("Country code", "countryCode"),
    ("Region", "regionName"),
    ("City", "city"),
    ("Timezone", "timezone"),
    ("ISP", "isp"),
    ("Organization", "org"),
    ("AS", "as"),
]


def fetch_exit_info(ip: str = "") -> dict:
    url = API_URL.format(query=ip)
    req = urllib.request.Request(url, headers={"User-Agent": "exit-ip/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.load(resp)
    if data.get("status") != "success":
        raise RuntimeError(data.get("message", "lookup failed"))
    return data


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="exit-ip",
        description="Check your current public IP exit info (geolocation + ISP).",
    )
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    parser.add_argument(
        "--ip",
        default="",
        metavar="ADDR",
        help="look up this IP address instead of your own exit IP",
    )
    args = parser.parse_args()

    try:
        data = fetch_exit_info(args.ip)
    except Exception as exc:  # network error, API error, bad IP, ...
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        width = max(len(label) for label, _ in FIELDS)
        for label, key in FIELDS:
            if data.get(key):
                print(f"{label:<{width}}  {data[key]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
