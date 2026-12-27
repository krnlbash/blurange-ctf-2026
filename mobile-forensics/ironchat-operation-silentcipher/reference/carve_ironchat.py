#!/usr/bin/env python3
"""Reproduce verified carving findings from the supplied IronChat image.

This is an evidence extractor, not a successful decryptor. It does not emit
an authenticated flag. All offsets apply only to the SHA-256 pinned below.
Requires Python 3, with no third-party modules.
"""
import argparse
import hashlib
import io
import itertools
import json
import lzma
import mmap
from pathlib import Path
import struct
import tempfile
import zipfile

EXPECTED = "6d6ef0d19945822b47299d10dea28fcf174e4a2e3895254e5afd9aea58fb729a"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("image", type=Path, help="userdata.img or userdata.img.xz")
    ap.add_argument("--out", type=Path, default=Path("ironchat_extracted"))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="ironchat_") as temporary:
        image = args.image
        if image.suffix == ".xz":
            image = Path(temporary) / "userdata.img"
            with lzma.open(args.image, "rb") as src, image.open("wb") as dst:
                while block := src.read(8 * 1024 * 1024):
                    dst.write(block)
        digest = hashlib.sha256()
        with image.open("rb") as src:
            while block := src.read(8 * 1024 * 1024):
                digest.update(block)
        if digest.hexdigest() != EXPECTED:
            raise SystemExit("Image SHA-256 mismatch; refusing fixed-offset extraction")
        print("Verified image SHA-256:", digest.hexdigest())
        with image.open("rb") as src:
            with mmap.mmap(src.fileno(), 0, access=mmap.ACCESS_READ) as disk:
                extract(disk, args.out)


def extract(disk, out):
    manifest = {"image_sha256": EXPECTED, "image_size": len(disk),
                "authenticated_flag": None, "files": [], "records": []}

    def save(name, offset, length):
        data = disk[offset:offset + length]
        (out / name).write_bytes(data)
        manifest["files"].append({"name": name, "offset": hex(offset),
                                  "length": length,
                                  "sha256": hashlib.sha256(data).hexdigest()})
        return data

    wav_start = 0x32A000
    assert disk[wav_start:wav_start + 4] == b"RIFF"
    save("carved_audio.wav", wav_start, 8 + struct.unpack_from("<I", disk, wav_start + 4)[0])
    note_start = 0x78A000
    note_end = disk.find(b"2026-06-01.\n", note_start) + len(b"2026-06-01.\n")
    save("invalidated_token_note.txt", note_start, note_end - note_start)
    gesture = save("gesture_candidate.bin", 0xF12000, 20)
    settings_start = 0x13E8000
    settings_end = disk.find(b"</settings>", settings_start) + len(b"</settings>")
    save("carved_settings.xml", settings_start, settings_end - settings_start)
    # Whole pages retain unknown fields without assuming a key-blob length.
    keystore = save("keystore_candidate_page.bin", 0x28F4000, 4096)
    runtime = save("runtime_candidate_page.bin", 0x5A2C000, 4096)
    database = save("carved_database.bin", 0xB750000, 4 * 4096)
    assert database[:16] == b"SQLite format 3\0"
    assert not any(database[100:])

    wal_start, page_size, frame_size = 0xB760000, 4096, 4120
    wal = save("carved_wal.bin", wal_start, 32 + 8 * frame_size)
    manifest["wal_header_hex"] = wal[:32].hex()
    for i in range(8):
        relative = 32 + i * frame_size
        page_start = relative + 24
        page = wal[page_start:page_start + page_size]
        assert page[0] == 13
        cells = int.from_bytes(page[3:5], "big")
        content_start = int.from_bytes(page[5:7], "big")
        assert cells == 1 and page[8:10] == b"\0\0"
        record = page[content_start:]
        version, record_id, counter = struct.unpack_from("<HII", record, 4)
        length_field = struct.unpack_from("<H", record, 30)[0]
        assert version == 1 and counter == i and len(record) == length_field + 92
        (out / f"record_{i:02d}.bin").write_bytes(record)
        manifest["records"].append({
            "frame": i, "frame_disk_offset": hex(wal_start + relative),
            "frame_header_hex": wal[relative:relative + 24].hex(),
            "record_disk_offset": hex(wal_start + page_start + content_start),
            "cell_pointer": 0, "content_start": content_start,
            "record_length": len(record), "prefix4_hex": record[:4].hex(),
            "u16_at_4": version, "u32_at_6": record_id,
            "u32_at_10": counter, "bytes14_30_hex": record[14:30].hex(),
            "u16_at_30": length_field, "record_hex": record.hex(),
            "authentication_verified": False})

    apk_start = 0x14C3E000
    eocd = disk.find(b"PK\x05\x06", apk_start, apk_start + 65536)
    assert eocd >= apk_start
    apk_end = eocd + 22 + struct.unpack_from("<H", disk, eocd + 20)[0]
    apk = save("carved_base.apk", apk_start, apk_end - apk_start)
    with zipfile.ZipFile(io.BytesIO(apk)) as archive:
        assert archive.testzip() is None
        dex = archive.read("classes.dex")
        native = archive.read("lib/arm64-v8a/libironchat_core.so")
        (out / "classes.dex").write_bytes(dex)
        (out / "libironchat_core.so").write_bytes(native)
        (out / "AndroidManifest.xml").write_bytes(archive.read("AndroidManifest.xml"))
        manifest["apk_entries"] = [{"name": x.filename, "length": x.file_size}
                                   for x in archive.infolist()]
    assert len(dex) == 264 and dex[:8] == b"DEX\n035\0" and not any(dex[8:])
    assert len(native) == 4586 and native[0x1000:0x1010] == bytes(16)
    labels = native[0x1010:].split(b"\0")
    assert all(all(32 <= ch <= 126 for ch in text) for text in labels)
    manifest["native_load_segment"] = {
        "offset": "0x1000", "size": 554,
        "zero_prefix_bytes": 16,
        "remaining_content": [text.decode() for text in labels if text]}
    manifest["key_candidates"] = {
        "keystore_bytes16_48": keystore[16:48].hex(),
        "runtime_record3_bytes8_40": runtime[136:168].hex(),
        "runtime_record3_bytes40_56": runtime[168:184].hex()}

    # Verify a secondary artifact independently. This is not used to claim
    # a session key or to identify either embedded flag-shaped string as real.
    for length in range(4, 10):
        for pattern in itertools.permutations(range(9), length):
            if hashlib.sha1(bytes(pattern)).digest() == gesture:
                manifest["gesture"] = {"zero_based": list(pattern),
                                       "one_based": "".join(str(n + 1) for n in pattern),
                                       "sha1_verified": True}
                break
        else:
            continue
        break

    (out / "findings.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("Carved eight records and APK/key/settings candidates into", out)
    print("Native segment: 16 zero bytes followed only by text labels.")
    print("No authenticated flag recovered; see findings.json.")


if __name__ == "__main__":
    main()
