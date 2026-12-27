# Pikachuuuuuuuuuuuu!

| | |
|---|---|
| Category | network-traffic-analysis |
| Points | 272 |
| Author | Muhammad Bin Yousaf |
| Status | REPRODUCED |
| Flag | `BluRange{dns_1s_th3_n3w_http}` |

## Challenge

Something was smuggled out in DNS queries among hundreds of normal lookups.

## Solution

1. Filter queries to `exfil.c2server.xyz`.
2. Sort the `NNN-hexdata` labels by number, join the hex and decode.

Run `python solve.py` (Python 3, no packages).

## Traps

The Base64-looking labels join to `BluRange{wr0ng_rabbit_h0le}`.

## Notes

Platform title "Pikachuuuuuuuuuuuu!"; author bundle name "Exfil by DNS" (folder slug).

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `CTF File - capture_bluerange.pcap` | 27460 | `b5a5f239444bc1c2f79e29ecb40af6cdb6e1867b2c2560fb5f55f9d2e7a8f795` |
