# Samz Traffic

> noisy capture, one thing stands out.

`network-traffic-analysis`  ·  `299 pts`  ·  `solved`

## how i did it

1. filter for ftp and read the PASS command.
2. base92 decode the password.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{d@ta_exf1ltr@t1i0n}`

</details>

## notes

same flag string as the Samz LOGS writeup, so double check which is which.

## files

`Samz_Traffic.pcap`
