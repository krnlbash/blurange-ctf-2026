"""Helpers for the disk-image challenges: .xz expansion and a read-only FAT32 reader."""
import contextlib, lzma, os, shutil, struct, sys, tempfile


@contextlib.contextmanager
def expanded(default_xz):
    """Yield an open raw image. Pass an already expanded image as argv[1] to skip decompression."""
    if len(sys.argv) > 1:
        with open(sys.argv[1], "rb") as f:
            yield f
        return
    fd, path = tempfile.mkstemp(suffix=".img")
    os.close(fd)
    try:
        with lzma.open(default_xz) as src, open(path, "wb") as dst:
            shutil.copyfileobj(src, dst, 1 << 22)
        with open(path, "rb") as f:
            yield f
    finally:
        os.remove(path)


class Fat32:
    """FAT32 volume at byte offset `base`. Deleted files are read as contiguous runs."""

    def __init__(self, f, base):
        self.f, self.base = f, base
        bs = self._at(base, 512)
        bps, spc, res, nfat = struct.unpack("<HBHB", bs[11:17])
        spf, self.root = struct.unpack("<I", bs[36:40])[0], struct.unpack("<I", bs[44:48])[0]
        self.fat, self.data, self.csz = base + res * bps, base + (res + nfat * spf) * bps, bps * spc

    def _at(self, off, n):
        self.f.seek(off)
        return self.f.read(n)

    def offset(self, cluster):
        return self.data + (cluster - 2) * self.csz

    def chain(self, c):
        out = []
        while 2 <= c < 0x0FFFFFF8 and len(out) < 1 << 20:
            out.append(c)
            c = struct.unpack("<I", self._at(self.fat + c * 4, 4))[0] & 0x0FFFFFFF
        return out

    def read(self, e):
        if e["deleted"]:
            return self._at(self.offset(e["cluster"]), e["size"])
        return b"".join(self._at(self.offset(c), self.csz) for c in self.chain(e["cluster"]))[:e["size"]]

    def walk(self, cluster=None, path="", dead=False):
        raw = b"".join(self._at(self.offset(c), self.csz) for c in ([cluster] if dead else self.chain(cluster or self.root)))
        lfn = []
        for i in range(0, len(raw), 32):
            e = raw[i:i + 32]
            if e[0] == 0:
                break
            if e[11] == 0x0F:
                lfn.append((e[1:11] + e[14:26] + e[28:32]).decode("utf-16le", "ignore").split("\0")[0])
                continue
            short = e[:8].decode("latin1").rstrip() + ("." + e[8:11].decode("latin1").rstrip() if e[8:11].strip() else "")
            name, lfn = "".join(reversed(lfn)) or short, []
            if short in (".", ".."):
                continue
            hi, lo = struct.unpack("<H", e[20:22])[0], struct.unpack("<H", e[26:28])[0]
            ent = dict(path=path + "/" + name, deleted=e[0] == 0xE5, cluster=hi << 16 | lo,
                       size=struct.unpack("<I", e[28:32])[0], dir=bool(e[11] & 0x10))
            yield ent
            if ent["dir"] and ent["cluster"] >= 2:
                yield from self.walk(ent["cluster"], ent["path"], ent["deleted"])


def open_sealed(blob, password):
    """BRSEAL1 envelope: magic(8) salt(16) nonce(12) ciphertext+tag; PBKDF2-SHA256 x180000; AES-256-GCM, AAD 'BRS1'."""
    import hashlib
    from ctfcrypto import gcm_decrypt
    assert blob[:8] == b"BRSEAL1\0"
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), blob[8:24], 180000, 32)
    return gcm_decrypt(key, blob[24:36], blob[36:], b"BRS1")


def ooxml_text(data):
    """Visible text of a .docx / .xlsx."""
    import html, io, re, zipfile
    z = zipfile.ZipFile(io.BytesIO(data))
    parts = [n for n in z.namelist() if n == "word/document.xml" or n.startswith("xl/sharedStrings") or n.startswith("xl/worksheets/")]
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", z.read(n).decode("utf8"))) for n in parts)
