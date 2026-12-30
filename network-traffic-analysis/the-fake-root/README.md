# The Fake Root

> spanning tree root bridge changed with no maintenance. find who did it.

`network-traffic-analysis`  ·  `299 pts`  ·  `solved`

## how i did it

1. parsed the bpdus and listed who claims root and at what priority.
2. in phantom_root.pcap (the live file), DE:AD:BE:EF:13:37 floods 25 priority-0 bpdus and the rest of the switches start following it.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{DE:AD:BE:EF:13:37}`

</details>

## watch out for

the three legit switches each send some priority-0 bpdus first, so dont jump on the first anomaly.

## notes

the accepted answer is just the bare uppercase mac, BluRange{DE:AD:BE:EF:13:37}. wrapped forms and the lowercase mac got rejected. an older version of this uses fake_root.pcap with a different attacker and a CTF style flag, dont mix them.

## files

`fake_root.pcap`, `phantom_root.pcap`
