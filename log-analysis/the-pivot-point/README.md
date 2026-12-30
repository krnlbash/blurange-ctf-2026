# The Pivot Point

> windows event log, find the entry point, the account they made, and the persistence.

`log-analysis`  ·  `281 pts`  ·  `solved`

## how i did it

1. 10.10.5.87 logs in as guest over rdp at 11:30.
2. it makes account svc_updater (4720) at 11:45, then a scheduled task (4698) at 11:57.
3. base64 decode the suffix of the task name. flag.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{3v3nt_c0rr3l4t10n_m4st3r}`

</details>

## watch out for

10.10.5.88 is just failed logons, decoy. helpdesk_temp is a legit account.

## files

`CTF File - New_system_events.txt`
