# BluRange CTF 2026

![challenges](https://img.shields.io/badge/29%20challenges-informational) ![solved](https://img.shields.io/badge/solved-24%2F29-success) ![python](https://img.shields.io/badge/python-3-blue) ![no deps](https://img.shields.io/badge/dependencies-none-green)

my writeups from BluRange CTF 2026. 29 challenges, one writeup each in my own words, the challenge files, and a small script that recovers the flag where i could write one.

no libraries to install, just python 3. the only shared code is a pure-python aes/fat32 helper in [`common/`](common/). some of these files are live malware samples, so only poke at them in a throwaway vm.

## the challenges

flags are hidden behind a dropdown in each writeup so you dont get spoiled by accident.

<details open>
<summary><b>forensics</b> (12)</summary>

| challenge | points | status |
|---|---|---|
| [Sam is FISHING!](forensics/sam-is-fishing/) | 170 | solved |
| [The Impostor's Envelope](forensics/the-impostors-envelope/) | 191 | solved |
| [Ghost in the Shell](forensics/ghost-in-the-shell/) | 212 | solved |
| [Emailulululululululululu](forensics/emailulululululululululu/) | 220 | solved |
| [The Malicious Attachment](forensics/the-malicious-attachment/) | 202 | open |
| [The Deleted Evidence](forensics/the-deleted-evidence/) | 202 | partial |
| [The Midnight Handoff](forensics/the-midnight-handoff/) | 220 | solved |
| [The Archive Within an Archive](forensics/the-archive-within-an-archive/) | 234 | solved |
| [The Phantom Artifact](forensics/the-phantom-artifact/) | 240 | partial |
| [AetherVault: Protocol Zero](forensics/aethervault-protocol-zero/) | 234 | solved |
| [BlackBanshee](forensics/blackbanshee/) | 500 | open |
| [The Witcher's Sign](forensics/the-witchers-sign/) | 500 | solved |

</details>

<details open>
<summary><b>log-analysis</b> (4)</summary>

| challenge | points | status |
|---|---|---|
| [The Pivot Point](log-analysis/the-pivot-point/) | 281 | solved |
| [Samz LOGS](log-analysis/samz-logs/) | 310 | solved |
| [Logluguluguluuuuu](log-analysis/logluguluguluuuuu/) | 265 | solved |
| [Araska Netrunner](log-analysis/araska-netrunner/) | 321 | solved |

</details>

<details open>
<summary><b>network-traffic-analysis</b> (4)</summary>

| challenge | points | status |
|---|---|---|
| [Pikachuuuuuuuuuuuu!](network-traffic-analysis/exfil-by-dns/) | 272 | solved |
| [Samz Traffic](network-traffic-analysis/covert-channel/) | 299 | solved |
| [The Drone Heist](network-traffic-analysis/the-drone-heist/) | 258 | solved |
| [The Fake Root](network-traffic-analysis/the-fake-root/) | 299 | solved |

</details>

<details open>
<summary><b>steganography</b> (3)</summary>

| challenge | points | status |
|---|---|---|
| [The Blind Bandit](steganography/the-blind-bandit/) | 310 | solved |
| [The Polyglot's Silence](steganography/the-polyglots-silence/) | ? | solved |
| [Polyglot PNG](steganography/polyglot-png/) | ? | solved |

</details>

<details open>
<summary><b>mobile-forensics</b> (3)</summary>

| challenge | points | status |
|---|---|---|
| [IronChat: Operation SilentCipher](mobile-forensics/ironchat-operation-silentcipher/) | 500 | open |
| [The Lost Executive](mobile-forensics/the-lost-executive/) | 299 | solved |
| [The Vault](mobile-forensics/the-vault/) | 321 | solved |

</details>

<details open>
<summary><b>malware-analysis</b> (2)</summary>

| challenge | points | status |
|---|---|---|
| [Azula's Trial](malware-analysis/azulas-trial/) | 396 | solved |
| [Operation DarkStealer: The Broken Banner](malware-analysis/the-broken-banner/) | ? | solved |

</details>

<details open>
<summary><b>threat-intelligence</b> (1)</summary>

| challenge | points | status |
|---|---|---|
| [Operation Phish-Hook](threat-intelligence/operation-phish-hook/) | 415 | partial |

</details>

## status words

- **solved**: solved, script in the folder
- **solved** (accepted): solved, flag accepted on the platform
- **solved**: solved, no script
- **partial**: got partway
- **open**: still open

where a writeup says CTF{...} or BlueRange{...}, thats literally what the file produces, not a typo. the mismatches are all listed in [CONFLICTS.md](CONFLICTS.md).

## not in here

four challenges i solved on the platform but never got the files for: Eid Breach, NCSA: Ghost in the Gradebook, BLACK ICE, Recycle Day.

