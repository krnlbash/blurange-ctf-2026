# The Deleted Evidence

| | |
|---|---|
| Category | forensics |
| Points | 202 |
| Author | Umer |
| Status | PARTIAL |
| Flag | not recorded |

## Challenge

Examine a seized ext2 device image and recover what was hidden.

## Solution

1. Decompress the image (volume `EVIDENCE_DISK`).
2. The comment in `vacation.jpg` and unallocated space both contain `PHANTOM_2026` ("Operation codename").

## Notes

The accepted flag was not recorded. The author bundle in `reference/` uses a DIFFERENT image whose flag is `CTF{d1sk_f0r3ns1cs_m4st3r}`; that flag belongs to the bundle image, not this one.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `phantom_disk.img.gz` | 10375 | `2482f5fcf2dd204bef3e00b9519d9869d1091d08c6cdd9defcfa24f65ecc1126` |
