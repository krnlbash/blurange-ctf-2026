# Samz LOGS

> evtx file, odd activity hidden in normal logs.

`log-analysis`  ·  `310 pts`  ·  `solved`

## how i did it

1. filter event id 4625.
2. one weird account name shows up 8 times: `6>UdB@;]^hHYbBK?U/L;CjC(VF+"`.
3. decode it as ascii85.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{l0g_@nalys1s}`

</details>

## watch out for

loads of random 8 char account names and some EventSystem noise.

## notes

the challenges own writeup flag is wrong. the file actually decodes to l0g_@nalys1s.

## files

`samz_logs.evtx`
