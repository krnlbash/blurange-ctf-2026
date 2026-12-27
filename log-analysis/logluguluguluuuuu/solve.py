#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, re

labels = []
for line in (F / "server_access.log").read_text(errors="replace").splitlines():
    m = re.search(r"query: ([A-Z2-7]+)\.\S*malicious-c2\.com", line) or re.search(r"([A-Z2-7]{6,})\.(?:\S+\.)?malicious-c2\.com", line)
    if m:
        print(line[:200])
        if m.group(1) not in labels:
            labels.append(m.group(1))
s = "".join(labels)
print(base64.b32decode(s + "=" * (-len(s) % 8)).decode())
