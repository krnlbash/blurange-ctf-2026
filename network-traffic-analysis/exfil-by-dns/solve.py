#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import re

raw = (F / "CTF File - capture_bluerange.pcap").read_bytes()
chunks = dict(re.findall(rb"(\d{3})-([0-9a-f]+)\x05exfil", raw))
for k in sorted(chunks):
    print(k.decode(), chunks[k].decode())
print(bytes.fromhex(b"".join(chunks[k] for k in sorted(chunks)).decode()).decode())
