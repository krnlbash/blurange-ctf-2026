# Samz LOGS

log-analysis, 310 pts, by SamE3R_Az@m (Sameer Azam).
flag: `BluRange{l0g_@nalys1s}`

## the gist

evtx file, odd activity hidden in normal logs.

## how i did it

1. filter event id 4625.
2. one weird account name shows up 8 times: `6>UdB@;]^hHYbBK?U/L;CjC(VF+"`.
3. decode it as ascii85.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

loads of random 8 char account names and some EventSystem noise.

## notes

author bundle calls it Traces in the Noise. the writeup flag is wrong, the file decodes to l0g_@nalys1s.

## files

`samz_logs.evtx`
