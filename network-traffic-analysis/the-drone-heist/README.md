# The Drone Heist

> intercepted drone telemetry, something buried in the control stream.

`network-traffic-analysis`  ·  `258 pts`  ·  `solved`

## how i did it

1. its mavlink over udp. read the STATUSTEXT messages.
2. join the parts tagged [1/3] to [3/3].
3. decode base64, then base32, then rot13.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{m4vl1nk_wh1sp3r3r}`

</details>

## watch out for

BluRange{u_got_tricked_l00k_d33per} sits in one packet. decoy.

## files

`intercepted.pcap`
