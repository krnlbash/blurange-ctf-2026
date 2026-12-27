#!/usr/bin/env python3
import sys
from pathlib import Path
F = Path(__file__).parent / "files"
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))

import io, zipfile
from diskimg import Fat32, expanded, ooxml_text, open_sealed

with expanded(F / "Midnight_Handoff.img.xz") as f:
    vol = Fat32(f, 2048 * 512)
    for e in vol.walk():
        print("DEL" if e["deleted"] else "   ", e["path"], "" if e["dir"] else e["size"])
        if e["path"].upper().endswith((".DOCX", ".XLSX")):
            print("       ", " ".join(ooxml_text(vol.read(e)).split())[:900])
        if e["path"].upper().endswith("R9F2B7C") or "$R9F2B7C" in e["path"].upper():
            sealed = vol.read(e)
z = zipfile.ZipFile(io.BytesIO(open_sealed(sealed, "CINDER-2704-EL3")))
for n in z.namelist():
    print("--", n); print(z.read(n).decode())
