# Polyglot PNG

| | |
|---|---|
| Category | steganography |
| Points | not recorded |
| Author | Zero-Day_Abdul (Abdul Rehman) |
| Status | REPRODUCED |
| Flag | `CTF{p0lygl0t_png_m4st3r}` |

## Challenge

A recovered artifact looks corrupted; the answer is hidden where few think to check.

## Solution

1. Read the PNG chunks; the `zTXt` chunk gives the password `z1pp3d_s3cr3t_k3y`.
2. A ZIP is appended after `IEND`; extract `secret.txt`.

Run `python solve.py` (Python 3, no packages).

## Traps

The image header has false dimensions and a false CRC.

## Notes

Platform title not recorded. The supplied ZIP is not actually encrypted. File produces `CTF{...}`; see CONFLICTS.md.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `evidence.png` | 933 | `99064b31510307dd571179ad5b202d8fb84fb6a965c092defecea358ceb44526` |
