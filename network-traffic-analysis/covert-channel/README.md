# Samz Traffic

| | |
|---|---|
| Category | network-traffic-analysis |
| Points | 299 |
| Author | SamE3R_Az@m (Sameer Azam) |
| Status | REPRODUCED |
| Flag | `BluRange{d@ta_exf1ltr@t1i0n}` |

## Challenge

One detail stands out in noisy network traffic.

## Solution

1. Filter for FTP and read the `PASS` command.
2. Decode the password as Base92.

Run `python solve.py` (Python 3, no packages).

## Notes

Platform title "Samz Traffic"; author bundle name "Covert Channel" (folder slug). Same flag string as the Samz LOGS writeup.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `Samz_Traffic.pcap` | 3605 | `e0ef229ab9109d696eff755df5df5619caa34ce8b5b156c1907e8f54e57f8d07` |
