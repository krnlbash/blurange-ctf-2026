#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, collections, re

# Account names are stored as UTF-16LE inside the binary XML, so no evtx parser is needed.
raw = (F / "samz_logs.evtx").read_bytes()
names = collections.Counter(m.decode("utf-16le") for m in re.findall(rb"(?:[!-u]\0){20,60}", raw))
for name, n in names.items():
    try:
        out = base64.a85decode(name)
    except ValueError:
        continue
    if re.fullmatch(rb"\w+\{[ -~]+\}", out):
        print(n, "x", name)
        print(out.decode())
