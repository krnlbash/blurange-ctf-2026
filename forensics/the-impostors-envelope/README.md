# The Impostor's Envelope

| | |
|---|---|
| Category | forensics |
| Points | 191 |
| Author | Muhammad Bin Yousaf |
| Status | REPRODUCED |
| Flag | `BluRange{sp00f_d3t3ct3d_4l1gnm3nt_f41l}` |

## Challenge

A CFO received a CEO-spoofing email asking for a $47,500 wire. Work out how it passed DMARC; the flag is in the attachment payload.

## Solution

1. `email.eml` shows dkim=fail, spf=pass, dmarc=fail, received from 198.51.100.42.
2. Row 4 of `dmarc_report.xml` has that IP with disposition `none`: SPF aligned on a subdomain under relaxed mode.
3. In `attachment.txt`, join the `Chr()` values and the literal in `sPayload`.
4. Base64-decode twice.

Run `python solve.py` (Python 3, no packages).

## Traps

The "Vendor Authorization Portal" link in the body is a decoy.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `attachment.txt` | 1145 | `33cc0bf80f96eaa1891c2f88a0b60c778a0bb0ccd0612f14e74517d2f93e2e5a` |
| `dmarc_report.xml` | 3421 | `576d45726f5bc219dfd068ac4e83d6409488ee2aa8526b5e3898e3a87a87f536` |
| `email.eml` | 2254 | `b9fc4740c97e24964a14d82771dbf50d485ce21d89b5ea54d5858209cb381d08` |
