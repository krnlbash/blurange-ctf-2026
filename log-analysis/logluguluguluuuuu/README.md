# Logluguluguluuuuu

> web access log. noisy attacker up front, the real one is quiet.

`log-analysis`  ·  `265 pts`  ·  `solved`

## how i did it

1. 45.142.212.100 steals an ssh key with url-encoded path traversal.
2. 77.83.246.11 then logs in with a key and fires 5 TXT queries at malicious-c2.com.
3. join the labels in time order and base32 decode.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`CTF{apt_hunt3r_thr34t_1nt3l}`

</details>

## watch out for

91.108.4.55 is the loud decoy, all 403s.

## notes

file gives CTF{...}, platform wanted BluRange. see CONFLICTS.md.

## files

`server_access.log`
