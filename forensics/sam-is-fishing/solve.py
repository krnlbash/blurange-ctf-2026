#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, re

A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"

def b45(s):
    out = b""
    for i in range(0, len(s), 3):
        c = [A.index(x) for x in s[i:i + 3]]
        n = sum(v * 45 ** k for k, v in enumerate(c))
        out += n.to_bytes(len(c) - 1, "big")
    return out

mail = (F / "Samz_PHISH.txt").read_text()
session = re.search(r"session=([A-Za-z0-9+/=]+)&", mail).group(1)
inner = base64.b64decode(session + "=" * (-len(session) % 4)).decode()
print("base64 ->", inner)
print(b45(inner).decode())
