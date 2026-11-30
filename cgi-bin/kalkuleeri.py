#!/usr/bin/env python3
import os
import sys
from urllib.parse import parse_qs
from index import *

sys.stdout.reconfigure(encoding="utf-8")

print("Content-Type: text/plain; charset=utf-8")
print()

query = parse_qs(os.environ.get("QUERY_STRING", ""), keep_blank_values=True)
hinded = query.get("hinne", [])
mahud = query.get("maht", [])
soovitud_str = query.get("soovitud", ["0"])[0].replace(",", ".")

for i in range(len(hinded)):
    if hinded[i] != '':
        hinded[i] = int(hinded[i])
    if mahud[i] != '':
        mahud[i] = float(mahud[i])

print(kalkulaator(hinded, mahud, float(soovitud_str)))
