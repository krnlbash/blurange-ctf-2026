#!/usr/bin/env python3
import sys
from pathlib import Path
F = Path(__file__).parent / "files"
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))

import base64, email, hashlib, re
from ctfcrypto import cbc_decrypt

msg = email.message_from_bytes((F / "suspicious_email.eml").read_bytes())
key = hashlib.md5(msg["Message-ID"].strip("<> ").encode()).hexdigest().encode()   # hex string used as ASCII -> AES-256
iv = base64.b64decode(re.search(r"iv=([^;]+)", msg["X-Mail-Routing"]).group(1))
pdf = next(p for p in msg.walk() if p.get_filename()).get_payload(decode=True)
ct = base64.b64decode(re.search(rb"/Creator \(([^)]+)\)", pdf).group(1))
print("key", key.decode(), " iv", iv.decode())
print(cbc_decrypt(key, iv, ct).decode())
