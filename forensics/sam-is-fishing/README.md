# Sam is FISHING!

| | |
|---|---|
| Category | forensics |
| Points | 170 |
| Author | SamE3R_Az@m (Sameer Azam) |
| Status | REPRODUCED |
| Flag | `BluRange{do_n0t_clic1k_m@lic10us_ema1l5}` |

## Challenge

A suspicious email sample hides information in its contents and structure.

## Solution

1. Take the `session=` value from the link in the email.
2. Base64-decode it.
3. Base45-decode the result.

Run `python solve.py` (Python 3, no packages).

## Traps

The `token=` parameter decodes to `}This is not the flag}`.

## Notes

Author bundle name: "Signal Among Static"; file `Incident_Report.txt`, byte-identical.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `Samz_PHISH.txt` | 752 | `19b458595374f0f03fe8b08aae84b0fdd8c0949822cb5c02108bef9e52c5d03f` |
