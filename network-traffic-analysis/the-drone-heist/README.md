# The Drone Heist

network-traffic-analysis, 258 pts, by U5M4N (M. Usman).
flag: `BluRange{m4vl1nk_wh1sp3r3r}`

## the gist

intercepted drone telemetry, something buried in the control stream.

## how i did it

1. it's mavlink over udp. read the STATUSTEXT messages.
2. join the parts tagged [1/3] to [3/3].
3. decode base64, then base32, then rot13.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

BluRange{u_got_tricked_l00k_d33per} sits in one packet. decoy.

## files

`intercepted.pcap`
