# Samz Traffic

network-traffic-analysis, 299 pts, by SamE3R_Az@m (Sameer Azam).
flag: `BluRange{d@ta_exf1ltr@t1i0n}`

## the gist

noisy capture, one thing stands out.

## how i did it

1. filter for ftp and read the PASS command.
2. base92 decode the password.

theres a script: `python solve.py` (python 3, no installs).

## notes

platform title is Samz Traffic, author bundle called it Covert Channel (folder name). same flag string as the Samz LOGS writeup.

## files

`Samz_Traffic.pcap`
