#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, re

mail = (F / "intercepted_email.txt").read_text()
print("X-Originating-IP:", re.search(r"X-Originating-IP: \[([\d.]+)\]", mail).group(1))
print(base64.b64decode(re.search(r"^[A-Za-z0-9+/=]{60,}$", mail, re.M).group(0)).decode())
print("ATT&CK: T1566 (Phishing). Malware family: look the hash up on VirusTotal (manual step).")
