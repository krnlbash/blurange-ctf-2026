# The Fake Root

| | |
|---|---|
| Category | network-traffic-analysis |
| Points | 299 |
| Author | Umer |
| Status | REPRODUCED + platform-accepted |
| Flag | `BluRange{DE:AD:BE:EF:13:37}` |

## Challenge

The spanning-tree root bridge changed without maintenance. Find the device responsible.

## Solution

1. List who claims to be root and with what priority.
2. In `phantom_root.pcap` (the live file), `DE:AD:BE:EF:13:37` floods 25 priority-0 BPDUs and the other switches then follow it.

Run `python solve.py` (Python 3, no packages).

## Traps

The three legitimate switches each send some priority-0 BPDUs first. In `fake_root.pcap` (author bundle) the attacker is a different MAC.

## Notes

Accepted form is the bare uppercase MAC: `BluRange{DE:AD:BE:EF:13:37}`. Wrapped forms and the lowercase MAC were rejected. The author bundle writeup describes `fake_root.pcap` (100 packets, `AA:BB:CC:11:22:33`, `CTF{...}`) and does not match the live challenge.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `fake_root.pcap` | 6824 | `f8ce19e3466f33e1981f43dee4de92cf893e524ddc17781c9eee424b6c875954` |
| `phantom_root.pcap` | 9816 | `98ac9e35783dd3a1ac2b23102fd4d9faf1c2804f11bce22d5e76e1181fcad1b6` |
