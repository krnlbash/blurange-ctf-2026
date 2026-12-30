# Pikachuuuuuuuuuuuu!

> dns exfil hidden among hundreds of normal lookups.

`network-traffic-analysis`  ·  `272 pts`  ·  `solved`

## how i did it

1. filter queries to exfil.c2server.xyz.
2. sort the NNN-hexdata labels by number, join the hex, decode.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{dns_1s_th3_n3w_http}`

</details>

## watch out for

the base64 looking labels join into BluRange{wr0ng_rabbit_h0le}. decoy.

## notes

platform title is Pikachuuuuuuuuuuuu!, the folder is named after the technique.

## files

`CTF File - capture_bluerange.pcap`
