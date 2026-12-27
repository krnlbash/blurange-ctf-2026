#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import re, struct, zipfile, zlib

png = (F / "evidence.png").read_bytes()
off = 8
while off < len(png):
    n, typ = struct.unpack(">I4s", png[off:off + 8])
    data = png[off + 8:off + 8 + n]
    print(typ.decode("latin1"), n)
    if typ == b"zTXt":
        text = zlib.decompress(data.split(b"\0", 1)[1][1:]).decode()
        password = re.search(r"ZIP Password: (\S+)", text).group(1)
    off += 12 + n
    if typ == b"IEND":
        break
with zipfile.ZipFile(F / "evidence.png") as z:       # the ZIP is appended after IEND
    for i in z.infolist():
        print(i.filename, "encrypted" if i.flag_bits & 1 else "not encrypted", "password:", password)
        print(z.read(i, pwd=password.encode()).decode())
