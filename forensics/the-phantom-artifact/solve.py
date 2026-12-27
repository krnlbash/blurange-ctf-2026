#!/usr/bin/env python3
import sys
from pathlib import Path
F = Path(__file__).parent / "files"
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))

import base64, re
from diskimg import expanded

# secret.dat is an NTFS alternate data stream on syslog.txt, resident in its MFT record.
# Its content is Base64 written backwards, so look for a run ending in reversed "Qmx1" ("Blu").
with expanded(F / "Challenge1_DeadDrop.vhd.xz") as f:
    tail, found = b"", None
    while not found and (block := f.read(1 << 24)):
        found = re.search(rb"={0,2}[A-Za-z0-9+/]{20,}1xmQ", tail + block)
        tail = block[-256:]
s = found.group(0).decode()
print("stored  :", s)
print("reversed:", s[::-1])
print(base64.b64decode(s[::-1]))
