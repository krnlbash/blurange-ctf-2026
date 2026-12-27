# The Pivot Point

| | |
|---|---|
| Category | log-analysis |
| Points | 281 |
| Author | Muhammad Bin Yousaf |
| Status | REPRODUCED |
| Flag | `BluRange{3v3nt_c0rr3l4t10n_m4st3r}` |

## Challenge

Find the entry point, the created account and the persistence in an exported Windows event log.

## Solution

1. 10.10.5.87 logs on as `guest` over RDP at 11:30.
2. It creates `svc_updater` (4720) at 11:45 and a scheduled task (4698) at 11:57.
3. Base64-decode the suffix of the task name.

Run `python solve.py` (Python 3, no packages).

## Traps

10.10.5.88 only produces failed logons. `helpdesk_temp` is a legitimate account.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `CTF File - New_system_events.txt` | 30042 | `317a14cf890b9181d4299215fcb5747fe385b176d4278d63797be314b0232853` |
