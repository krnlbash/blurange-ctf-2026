#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, re

line = next(l for l in (F / "attachment.txt").read_text().splitlines() if l.strip().startswith("sPayload ="))
payload = "".join(chr(int(n)) if n else s for n, s in re.findall(r'Chr\((\d+)\)|"([^"]+)"', line))
once = base64.b64decode(payload)
print("first decode  ->", once.decode())
print(base64.b64decode(once).decode())
