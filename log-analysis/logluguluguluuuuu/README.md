# Logluguluguluuuuu

| | |
|---|---|
| Category | log-analysis |
| Points | 265 |
| Author | Zero-Day_Abdul (Abdul Rehman) |
| Status | REPRODUCED |
| Flag | `CTF{apt_hunt3r_thr34t_1nt3l}` |

## Challenge

A noisy attacker distracts from a quieter one who is leaking data.

## Solution

1. 45.142.212.100 reads an SSH key by URL-encoded path traversal.
2. 77.83.246.11 then logs in with a key and sends five TXT queries to `malicious-c2.com`.
3. Join the labels in time order and Base32-decode.

Run `python solve.py` (Python 3, no packages).

## Traps

91.108.4.55 is the noisy decoy.

## Notes

Author bundle name: "APT hunter". File produces `CTF{...}`; see CONFLICTS.md.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `server_access.log` | 1018573 | `6098c86cb48f97affd71d5ab83b4dfdcc8ce98aa07257cfaac0d9ad56343f41e` |
