#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, codecs, re

raw = (F / "intercepted.pcap").read_bytes()
parts = dict(re.findall(rb"\[(\d)/3\]:([A-Za-z0-9+/=]+)", raw))
s = b"".join(parts[k] for k in sorted(parts))
print("reassembled:", s.decode())
print(codecs.decode(base64.b32decode(base64.b64decode(s)).decode(), "rot13"))
