# conflicts and gaps

stuff that didnt line up while i was solving these, kept here so the writeups stay clean.

## flag prefix is wrong in the file

the platform format is `BluRange{...}`, but a few challenges hand you something else. i left the writeup showing what the file actually produces.

| challenge | file gives | what the platform wanted |
|---|---|---|
| Ghost in the Shell | `BlueRange{...}` | `BluRange{...}` |
| Emailulululululululululu | `CTF{...}` | `BluRange{...}` |
| Logluguluguluuuuu | `CTF{...}` | `BluRange{...}` |
| Polyglot PNG | `CTF{...}` | `BluRange{...}` |
| Azula's Trial | `BlueRange{...}` | `BluRange{...}` |
| The Blind Bandit | `BlueRange{...}` | `BluRange{...}` |

## flags i never pinned down

- **The Phantom Artifact**: the stored text has two corrupt bytes, so there is no clean flag to read. not guessing.
- **The Deleted Evidence**: only found `PHANTOM_2026`. a different version of this challenge uses another image whose flag is `CTF{d1sk_f0r3ns1cs_m4st3r}`, which is not this one.
- **The Malicious Attachment**: never got the .eml, so nothing to test.
- **IronChat**, **BlackBanshee**: still open.
- **Operation Phish-Hook**: got the ip and the technique, couldnt verify the malware family offline.

## format gotchas that cost me submits

- **The Lost Executive**: the place name needs underscores, not spaces. the spaced form got rejected.
- **The Fake Root**: only the bare uppercase mac works, `BluRange{DE:AD:BE:EF:13:37}`. wrapped and lowercase got rejected.
- **Araska Netrunner**: the platform takes `BluRange{...}`, `BlueRange{...}` or just the bare value.

## two versions of the same challenge

- **The Fake Root**: an older capture (`fake_root.pcap`, a different attacker mac, CTF style flag) floats around. the live one is `phantom_root.pcap`.
- **The Deleted Evidence**: see above, two different disk images.

## points

the forensics points are the final scoreboard values. the rest are what i saw during the event, before the scores decayed, so treat them as rough. a few i never wrote down.
