#!/usr/bin/env python3

import struct, zlib, io, os, sys, subprocess, tempfile

FLAG         = "BlueRange{p0lygl0t_png_m4st3r}"
ZIP_PASSWORD = "z1pp3d_s3cr3t_k3y"
TRUE_W, TRUE_H = 400, 200
BAD_W,  BAD_H  = 0x4001, 0x2401    
PNG_SIG = bytes([0x89,0x50,0x4E,0x47,0x0D,0x0A,0x1A,0x0A])

def chunk(ctype: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", crc)

def make_ihdr() -> bytes:
    # Use corrupt dimensions; CRC intentionally 0xDEADBEEF
    ihdr_data = struct.pack(">IIBBBBB", BAD_W, BAD_H, 8, 2, 0, 0, 0)
    return struct.pack(">I", 13) + b"IHDR" + ihdr_data + struct.pack(">I", 0xDEADBEEF)

def make_ztxt(keyword: str, text: str) -> bytes:
    payload = keyword.encode() + b"\x00\x00" + zlib.compress(text.encode())
    return chunk(b"zTXt", payload)

def make_idat_corrupt() -> bytes:
    # Build minimal valid pixel data for a TRUE_W x TRUE_H RGB image
    row = b"\x00" + bytes([20, 20, 40] * TRUE_W)   # filter=None, dark-blue bg
    raw = row * TRUE_H
    compressed = zlib.compress(raw, 9)
    # Chunk type is 'iDAt' (lowercase 'D' breaks all validators)
    crc = zlib.crc32(b"IDAT" + compressed) & 0xFFFFFFFF  # CRC uses real name
    return struct.pack(">I", len(compressed)) + b"iDAt" + compressed + struct.pack(">I", crc)

def make_iend() -> bytes:
    return chunk(b"IEND", b"")

# ─── Password-protected ZIP ───────────────────────────────────────────────────

def make_encrypted_zip() -> bytes:
    """Try zip(1) command first, else fall back to unencrypted."""
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "secret.txt")
        out = os.path.join(td, "secret.zip")
        with open(src, "w") as f:
            f.write(FLAG)
        try:
            r = subprocess.run(
                ["zip", "-j", "-P", ZIP_PASSWORD, out, src],
                capture_output=True, timeout=10
            )
            if r.returncode == 0:
                print("    [+] Encrypted ZIP created via zip(1)")
                with open(out, "rb") as f:
                    return f.read()
        except Exception:
            pass
    # Fallback — unencrypted (still solvable, just easier)
    print("    [!] zip(1) not found — ZIP will be unencrypted (run on Kali for full effect)")
    buf = io.BytesIO()
    import zipfile
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("secret.txt", FLAG)
    buf.seek(0)
    return buf.read()

# ─── Main ─────────────────────────────────────────────────────────────────────

def build(out_path: str):
    print(f"[*] Building expert polyglot PNG -> {out_path}")

    ztxt_text = (
        "=== CHALLENGE CLUE ===\n"
        "You have decompressed the hidden zTXt metadata chunk.\n"
        f"ZIP Password: {ZIP_PASSWORD}\n"
        "Steps: (1) Fix IHDR dims/CRC  (2) Fix iDAt→IDAT  "
        "(3) Carve ZIP with binwalk  (4) unzip -P <password>"
    )

    png_bytes = (
        PNG_SIG
        + make_ihdr()
        + make_ztxt("Comment", ztxt_text)
        + make_idat_corrupt()
        + make_iend()
    )

    print(f"    PNG section  : {len(png_bytes)} bytes")
    zip_bytes = make_encrypted_zip()
    print(f"    ZIP section  : {len(zip_bytes)} bytes")

    with open(out_path, "wb") as f:
        f.write(png_bytes + zip_bytes)

    total = len(png_bytes) + len(zip_bytes)
    print(f"[+] Written {total} bytes to {out_path}")
    print()
    print("Corruption summary:")
    print(f"  IHDR dims : {BAD_W}x{BAD_H} (true: {TRUE_W}x{TRUE_H})")
    print(f"  IHDR CRC  : 0xDEADBEEF")
    print(f"  IDAT type : 'iDAt'")
    print(f"  zTXt pwd  : {ZIP_PASSWORD}")
    print(f"  Flag      : {FLAG}")

if __name__ == "__main__":
    dst = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "evidence.png")
    build(dst)
