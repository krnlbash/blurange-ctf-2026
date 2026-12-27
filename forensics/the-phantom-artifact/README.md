# The Phantom Artifact

| | |
|---|---|
| Category | forensics |
| Points | 240 |
| Author | Muhammad Bin Yousaf |
| Status | PARTIAL |
| Flag | not recorded |

## Challenge

An insider concealed data in place on a workstation disk image. Extract it.

## Solution

1. The NTFS volume has an alternate data stream `syslog.txt:secret.dat`.
2. Reverse its text and Base64-decode it.

Run `python solve.py` (Python 3, no packages).

## Traps

`backup_archive.dat` is ~1 GB of zeros.

## Notes

The stored text decodes to `BluRange{P4rt_1\xd2 4d5_1n_7h3_h1dnt}`: two bytes are damaged. The accepted flag was not recorded and is not guessed here. Image SHA-256 matches the platform value.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `Challenge1_DeadDrop.vhd.xz` | 287812 | `88f604af80e9bad1c36b718b380af1bb1ce6cabf281bac7ffea455b64719c10b` |
