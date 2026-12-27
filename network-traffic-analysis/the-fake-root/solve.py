#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import collections, struct

mac = lambda b: b.hex(":").upper()
for name in ("fake_root.pcap", "phantom_root.pcap"):
    raw, off, runs = (F / name).read_bytes(), 24, []
    while off < len(raw):
        n = struct.unpack("<I", raw[off + 8:off + 12])[0]
        p, off = raw[off + 16:off + 16 + n], off + 16 + n
        b = p[17:]                                   # 802.3 header (14) + LLC (3), then the BPDU
        row = (mac(p[6:12]), b[3], int.from_bytes(b[5:7], "big") if b[3] != 0x80 else None, mac(b[7:13]) if b[3] != 0x80 else None)
        if runs and runs[-1][0] == row:
            runs[-1][1] += 1
        else:
            runs.append([row, 1])
    print("==", name)
    for (src, typ, prio, root), n in runs:
        print(f"{n:4} x src={src} type={typ:#04x} root_prio={prio} root={root}")
    print("priority-0 root claims sent by:", sorted({r[0] for r, _ in runs if r[2] == 0}))
