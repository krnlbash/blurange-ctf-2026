#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, codecs

text = (F / "transmission.pdf").read_bytes().decode("utf8", "ignore")
bits = "".join({"\u200b": "0", "\u200c": "1"}.get(c, "") for c in text)
b64 = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits) - 7, 8))
msg = base64.b64decode(b64).decode()
print(msg)
print(codecs.decode(msg.split("ROT13:")[1].strip(), "rot13"))
