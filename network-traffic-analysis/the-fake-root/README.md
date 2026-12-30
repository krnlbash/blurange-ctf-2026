# The Fake Root

network-traffic-analysis, 299 pts, by Umer.
flag: `BluRange{DE:AD:BE:EF:13:37}`
accepted.

## the gist

spanning tree root bridge changed with no maintenance. find who did it.

## how i did it

1. parsed the bpdus and listed who claims root and at what priority.
2. in phantom_root.pcap (the live file), DE:AD:BE:EF:13:37 floods 25 priority-0 bpdus and the rest of the switches start following it.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

the three legit switches each send some priority-0 bpdus first, so don't jump on the first anomaly.

## notes

the accepted answer is just the bare uppercase mac, BluRange{DE:AD:BE:EF:13:37}. wrapped forms and the lowercase mac got rejected. the author bundle's fake_root.pcap is a different older file (AA:BB:CC:11:22:33, CTF prefix) and doesn't match the live one.

## files

`fake_root.pcap`, `phantom_root.pcap`
