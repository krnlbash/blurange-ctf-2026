#!/usr/bin/env python3
import sys
from pathlib import Path
F = Path(__file__).parent / "files"
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))

import hashlib, hmac, io, mmap, re, struct, tarfile, zlib
from ctfcrypto import ctr
from diskimg import expanded

mac = lambda k, d: hmac.new(k, d, hashlib.sha256).digest()

with expanded(F / "aethervault-reissue.raw.xz") as f:
    m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    # Superblock: only the real one has version 1 and a table pointer inside the image.
    sb = m.find(b"AETH\x01\x00")
    _, ver, count, flags = struct.unpack("<4s3H", m[sb:sb + 10])
    iv, table_off, entries = m[sb + 16:sb + 32], *struct.unpack("<QI", m[sb + 48:sb + 60])
    table_mac = m[sb + 64:sb + 96]
    print(f"superblock {sb:#x} v{ver} chunks={count} iv={iv} table={table_off:#x} x{entries}")
    # key_b: RAX || RBX from the kernel oops; key_a: node UUID through the S-box stored right before it.
    regs = [bytes.fromhex(re.search(rb"%s:\s*(?:0x)?([0-9a-fA-F]{16})" % r, m).group(1).decode()) for r in (b"RAX", b"RBX")]
    key_b = b"".join(regs)
    table = m[table_off:table_off + entries * 32]
    for hit in re.finditer(rb"AETHR_NODE_07XZ9", m):
        uuid, sbox = hit.group(0), m[hit.start() - 256:hit.start()]
        key_a = bytes(sbox[b] for b in uuid)
        master = mac(key_a, key_b + b"AETHER_KDF_STAGE1")
        if mac(master, table) == table_mac:
            break
    else:
        raise SystemExit("table MAC never verified")
    print("table MAC verified, S-box + UUID at", hex(hit.start() - 256))
    payload_key = hashlib.sha256(key_a + key_b + b"AETHER_PROTOCOL_ZERO_PAYLOAD").digest()
    index = ctr(master, iv, table)
    live = [struct.unpack("<Q4HI", index[i:i + 20]) for i in range(0, len(index), 32)]
    live = sorted((e for e in live if e[4] == 1), key=lambda e: e[2])
    out = b""
    for off, phys, seq, xform, _, crc in live:
        hdr, data = m[off:off + 64], m[off + 64:off + 64 + 0x10000]
        assert hdr[:4] == b"CHNK" and mac(master, data) == hdr[16:48], "chunk MAC"
        plain = bytes((((b << 3) | (b >> 5)) & 255) ^ ((xform + (i & 255)) & 255) for i, b in enumerate(data))
        assert zlib.crc32(plain) == crc, "chunk CRC"
        out += plain
    print(len(live), "chunks: every MAC and CRC verified")
    m.close()
with tarfile.open(fileobj=io.BytesIO(ctr(payload_key, iv, out))) as t:
    for i in t:
        print("--", i.name, i.size)
        if i.isfile() and i.size < 5000:
            print(t.extractfile(i).read().decode("utf8", "replace"))
