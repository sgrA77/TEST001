#!/usr/bin/env python3
"""L3CMP_FETCH.py - 반도체 ETF(SOXX·USD) vs S&P500 3x(UPRO)·다우 3x(UDOW) 비교용 일봉(종가·수정종가) -> l3cmp.json (GitHub Actions)"""
import json, time, requests
UA = {"User-Agent": "Mozilla/5.0"}
SYMS = ["SOXX", "USD", "UPRO", "UDOW", "SPY", "DIA", "SOXL"]
P1 = 1262304000  # 2010-01-01
out = {}
for s in SYMS:
    for host in ("query1", "query2"):
        try:
            r = requests.get(f"https://{host}.finance.yahoo.com/v8/finance/chart/{s}?period1={P1}&period2=1900000000&interval=1d&events=div%7Csplit", headers=UA, timeout=60)
            j = r.json()["chart"]["result"][0]
            q = j["indicators"]["quote"][0]; adj = j["indicators"]["adjclose"][0]["adjclose"]
            rows = [[t, q["close"][i], adj[i]] for i, t in enumerate(j["timestamp"]) if q["close"][i] is not None and adj[i] is not None]
            out[s] = {"rows": rows}; print(s, len(rows)); break
        except Exception as e:
            print("::warning::", s, host, e); time.sleep(2)
json.dump(out, open("l3cmp.json", "w"))
