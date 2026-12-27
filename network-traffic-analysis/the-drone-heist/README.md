# The Drone Heist

| | |
|---|---|
| Category | network-traffic-analysis |
| Points | 258 |
| Author | U5M4N (M. Usman) |
| Status | REPRODUCED |
| Flag | `BluRange{m4vl1nk_wh1sp3r3r}` |

## Challenge

Something is buried in an intercepted drone telemetry feed.

## Solution

1. The traffic is MAVLink over UDP; read the STATUSTEXT messages.
2. Join the parts labelled `[1/3]` to `[3/3]`.
3. Decode Base64, then Base32, then ROT13.

Run `python solve.py` (Python 3, no packages).

## Traps

`BluRange{u_got_tricked_l00k_d33per}`.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `intercepted.pcap` | 5489 | `c3a516e65b6e6435d367022d5184b4398b8d038dbc2e015d1bb40f64d4ab4158` |
