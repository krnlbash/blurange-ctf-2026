# Samz LOGS

| | |
|---|---|
| Category | log-analysis |
| Points | 310 |
| Author | SamE3R_Az@m (Sameer Azam) |
| Status | REPRODUCED |
| Flag | `BluRange{l0g_@nalys1s}` |

## Challenge

Find the unusual activity hidden among routine log entries.

## Solution

1. Filter Event ID 4625.
2. One odd account name appears eight times: `6>UdB@;]^hHYbBK?U/L;CjC(VF+"`.
3. Decode it as Ascii85.

Run `python solve.py` (Python 3, no packages).

## Traps

Dozens of random 8-character account names and seven EventSystem events.

## Notes

Author bundle name: "Traces in the Noise".

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `samz_logs.evtx` | 13701120 | `516d58e565192529edf829cb1e46f0d3362fadf7546e7b33a4633949d6910772` |
