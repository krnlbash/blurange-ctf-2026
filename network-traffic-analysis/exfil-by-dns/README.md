# Pikachuuuuuuuuuuuu!

network-traffic-analysis, 272 pts, by Muhammad Bin Yousaf.
flag: `BluRange{dns_1s_th3_n3w_http}`

## the gist

dns exfil hidden among hundreds of normal lookups.

## how i did it

1. filter queries to exfil.c2server.xyz.
2. sort the NNN-hexdata labels by number, join the hex, decode.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

the base64 looking labels join into BluRange{wr0ng_rabbit_h0le}. decoy.

## notes

platform title is Pikachuuuuuuuuuuuu!, author bundle called it Exfil by DNS (that's the folder name).

## files

`CTF File - capture_bluerange.pcap`
