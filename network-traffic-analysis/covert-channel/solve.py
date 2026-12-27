#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import re

def b92(s):
    v = [0 if c == "!" else ord(c) - 34 if "#" <= c <= "_" else ord(c) - 35 for c in s]
    bits = "".join(format(v[i] * 91 + v[i + 1], "013b") for i in range(0, len(v) - 1, 2))
    if len(v) % 2:
        bits += format(v[-1], "06b")
    return bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits) - 7, 8))

pw = re.search(rb"PASS ([ -~]+)", (F / "Samz_Traffic.pcap").read_bytes()).group(1).decode()
print("FTP PASS:", pw)
print(b92(pw))
