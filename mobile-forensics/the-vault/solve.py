#!/usr/bin/env python3
import lzma, os, shutil, sqlite3, sys, tempfile
from base64 import b64decode
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from ctfcrypto import cbc_decrypt

F = Path(__file__).parent / "files"
# Pass an already-expanded vault.db as argv[1] to skip the ~1 GB decompression.
if len(sys.argv) > 1:
    db = sys.argv[1]; tmp = None
else:
    fd, db = tempfile.mkstemp(suffix=".db"); os.close(fd); tmp = db
    with lzma.open(F / "vault.db.xz") as s, open(db, "wb") as d:
        shutil.copyfileobj(s, d, 1 << 22)
try:
    c = sqlite3.connect("file:" + db.replace("\\", "/") + "?mode=ro", uri=True)
    ct, fp = c.execute("select sync_payload, device_fingerprint from offline_sync_queue").fetchone()
    iv = bytes.fromhex(fp)
    print("IV:", iv)
    frags = []
    for cid, addr in c.execute("select id, trace_addr from fcm_analytics where event_trigger='app_background_sync'"):
        try:
            d = bytes.fromhex(addr)
        except ValueError:
            continue
        if d.isascii() and d.isalpha():                      # the four real fragments are printable letters
            frags.append((cid, d.decode()))
    frags.sort()
    key = "".join(d for _, d in frags).encode()
    print("fragments:", frags)
    print("key:", key.decode(), f"({len(key)} bytes -> AES-128-CBC)")
    print(cbc_decrypt(key, iv, b64decode(ct)).decode())
    c.close()
finally:
    if tmp:
        os.remove(tmp)
