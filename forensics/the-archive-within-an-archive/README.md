# The Archive Within an Archive

| | |
|---|---|
| Category | forensics |
| Points | 234 |
| Author | Afham |
| Status | REPRODUCED |
| Flag | `BluRange{d3l3t3d_vhd_n3st3d_c0ld_st0r4g3}` |

## Challenge

A retired virtual disk was deleted from an archive volume. Find the one approved release token.

## Solution

1. `RESTORE.docx` gives family `ORBIT` and accepts release `742C`.
2. Recover the deleted `$R44BC2A`, which is `COLDSTORE_742C.vhd`.
3. Inside it, `RELEASE_ORDER.docx` gives operator `L9` and `CAPSULE_742C.vhd` is a second nested disk.
4. Recover the deleted `$R1C4D89` from the capsule; its SHA-256 equals `APPROVED_SHA256.txt`.
5. Decrypt with `ORBIT-742C-L9` (same envelope as The Midnight Handoff).

Run `python solve.py` (Python 3, no packages).

## Traps

Four fake flags, the superseded 742B disk, and revoked operator code `R2`.

## Notes

Image SHA-256 matches the platform value.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `Archive_Within_Archive.img.xz` | 264132 | `ad8664913f728eee8c6108b40433ed01b6c5b62b85792f06b8116015fe2b9a32` |
