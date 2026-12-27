#!/usr/bin/env python3
import sys
from pathlib import Path
F = Path(__file__).parent / "files"
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))

import hashlib, io, zipfile
from diskimg import Fat32, expanded, ooxml_text, open_sealed

def show(vol, title):
    print("==", title)
    got = {}
    for e in vol.walk():
        if e["dir"]:
            continue
        print("DEL" if e["deleted"] else "   ", e["path"], e["size"])
        got[e["path"].rsplit("/", 1)[1].upper()] = e
        if e["path"].lower().endswith(".docx"):
            print("       ", " ".join(ooxml_text(vol.read(e)).split())[:700])
        elif e["path"].lower().endswith(".txt") and e["size"] < 2000:
            print("       ", " ".join(vol.read(e).decode("utf8", "replace").split())[:500])
    return got

with expanded(F / "Archive_Within_Archive.img.xz") as f:
    outer = Fat32(f, 2048 * 512)
    files = show(outer, "outer image")
    approved = outer.read(files["APPROVED_SHA256.TXT"]).decode()
    cold = Fat32(f, outer.offset(files["$R44BC2A.VHD"]["cluster"] if "$R44BC2A.VHD" in files else files["$R44BC2A"]["cluster"]) + 2048 * 512)
    files = show(cold, "deleted COLDSTORE_742C.vhd")
    cap = files["CAPSULE_742C.VHD"]
    chain = cold.chain(cap["cluster"])
    assert cap["deleted"] or chain == list(range(chain[0], chain[0] + len(chain))), "capsule is fragmented"
    capsule = Fat32(f, cold.offset(cap["cluster"]) + 2048 * 512)
    files = show(capsule, "CAPSULE_742C.vhd")
    sealed = capsule.read(next(e for n, e in files.items() if n.startswith("$R1C4D89")))
digest = hashlib.sha256(sealed).hexdigest()
print("sealed packet sha256", digest, "approved" if digest in approved else "NOT approved")
z = zipfile.ZipFile(io.BytesIO(open_sealed(sealed, "ORBIT-742C-L9")))
for n in z.namelist():
    print("--", n); print(z.read(n).decode())
