# The Polyglot's Silence

| | |
|---|---|
| Category | steganography |
| Points | not recorded |
| Author | Saniya Arshad |
| Status | REPRODUCED |
| Flag | `BluRange{Z3r0_W1dth_1s_Tricky_St3g0}` |

## Challenge

A file named `transmission.pdf` will not open in any reader.

## Solution

1. It is a JPEG with a PDF signature.
2. The sentence at the end hides zero-width characters: U+200B is 0, U+200C is 1.
3. Convert to ASCII, Base64-decode, then ROT13.

Run `python solve.py` (Python 3, no packages).

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `transmission.pdf` | 5272 | `013ab329401fc9fe18d72c806b19ca1533eeb59523933674b2a6602b76644296` |
