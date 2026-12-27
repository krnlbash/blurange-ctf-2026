# BluRange CTF writeups

Challenges from the BluRange CTF (AUCSS, October 2026). **This repo contains spoilers, including flags.**

Each folder has a `README.md` writeup, the challenge `files/`, a `solve.py` where one exists, and the author material in `reference/`. Disagreements and gaps are in [CONFLICTS.md](CONFLICTS.md).

| Name | Category | Points | Author | Status |
|---|---|---|---|---|
| [AetherVault: Protocol Zero](forensics/aethervault-protocol-zero/) | forensics | 234 | Impulse | REPRODUCED |
| [BlackBanshee](forensics/blackbanshee/) | forensics | 500 | Impulse | NOT SOLVED HERE |
| [Emailulululululululululu](forensics/emailulululululululululu/) | forensics | 220 | Zero-Day_Abdul (Abdul Rehman) | REPRODUCED |
| [Ghost in the Shell](forensics/ghost-in-the-shell/) | forensics | 212 | Saniya Arshad | REPRODUCED |
| [Sam is FISHING!](forensics/sam-is-fishing/) | forensics | 170 | SamE3R_Az@m (Sameer Azam) | REPRODUCED |
| [The Archive Within an Archive](forensics/the-archive-within-an-archive/) | forensics | 234 | Afham | REPRODUCED |
| [The Deleted Evidence](forensics/the-deleted-evidence/) | forensics | 202 | Umer | PARTIAL |
| [The Impostor's Envelope](forensics/the-impostors-envelope/) | forensics | 191 | Muhammad Bin Yousaf | REPRODUCED |
| [The Malicious Attachment](forensics/the-malicious-attachment/) | forensics | 202 | Umer | PARTIAL |
| [The Midnight Handoff](forensics/the-midnight-handoff/) | forensics | 220 | Umer | REPRODUCED |
| [The Phantom Artifact](forensics/the-phantom-artifact/) | forensics | 240 | Muhammad Bin Yousaf | PARTIAL |
| [The Witcher's Sign](forensics/the-witchers-sign/) | forensics | 500 | tomcatfisher | AUTHOR FLAG ONLY |
| [Araska Netrunner](log-analysis/araska-netrunner/) | log-analysis | 321 | tomcatfisher / fishertomcat (Syed Nayalish bundle) | REPRODUCED |
| [Logluguluguluuuuu](log-analysis/logluguluguluuuuu/) | log-analysis | 265 | Zero-Day_Abdul (Abdul Rehman) | REPRODUCED |
| [Samz LOGS](log-analysis/samz-logs/) | log-analysis | 310 | SamE3R_Az@m (Sameer Azam) | REPRODUCED |
| [The Pivot Point](log-analysis/the-pivot-point/) | log-analysis | 281 | Muhammad Bin Yousaf | REPRODUCED |
| [Azula's Trial](malware-analysis/azulas-trial/) | malware-analysis | 396 | tomcatfisher / fishertomcat (Syed Nayalish bundle) | AUTHOR FLAG ONLY |
| [Operation DarkStealer: The Broken Banner](malware-analysis/the-broken-banner/) | malware-analysis | not recorded | U5M4N (M. Usman) | REPRODUCED |
| [IronChat: Operation SilentCipher](mobile-forensics/ironchat-operation-silentcipher/) | mobile-forensics | 500 | Impulse | NOT SOLVED HERE |
| [The Lost Executive](mobile-forensics/the-lost-executive/) | mobile-forensics | 299 | Saniya Arshad | REPRODUCED + platform-accepted |
| [The Vault](mobile-forensics/the-vault/) | mobile-forensics | 321 | Saniya Arshad | REPRODUCED + platform-accepted |
| [Pikachuuuuuuuuuuuu!](network-traffic-analysis/exfil-by-dns/) | network-traffic-analysis | 272 | Muhammad Bin Yousaf | REPRODUCED |
| [Samz Traffic](network-traffic-analysis/covert-channel/) | network-traffic-analysis | 299 | SamE3R_Az@m (Sameer Azam) | REPRODUCED |
| [The Drone Heist](network-traffic-analysis/the-drone-heist/) | network-traffic-analysis | 258 | U5M4N (M. Usman) | REPRODUCED |
| [The Fake Root](network-traffic-analysis/the-fake-root/) | network-traffic-analysis | 299 | Umer | REPRODUCED + platform-accepted |
| [Polyglot PNG](steganography/polyglot-png/) | steganography | not recorded | Zero-Day_Abdul (Abdul Rehman) | REPRODUCED |
| [The Blind Bandit](steganography/the-blind-bandit/) | steganography | 310 | tomcatfisher / fishertomcat (Syed Nayalish bundle) | AUTHOR FLAG ONLY |
| [The Polyglot's Silence](steganography/the-polyglots-silence/) | steganography | not recorded | Saniya Arshad | REPRODUCED |
| [Operation Phish-Hook](threat-intelligence/operation-phish-hook/) | threat-intelligence | 415 | U5M4N (M. Usman) | PARTIAL |

**Points** are as seen on the scoreboard or in the organiser export; CTF scores decay with solves, so some are snapshots. "not recorded" means no source gave a value.

**Status** describes the evidence in this repo, not whether the platform accepted a flag unless stated:

- `REPRODUCED` (17): script derives the flag from the files.
- `REPRODUCED + platform-accepted` (3): script derives it and the platform accepted this exact flag.
- `AUTHOR FLAG ONLY` (3): flag taken from the author writeup, not re-derived.
- `PARTIAL` (4): some steps check out, flag or a key step missing.
- `NOT SOLVED HERE` (2): no solution.

Some flags read `BlueRange{...}` or `CTF{...}` — that is what the files produce. See CONFLICTS.md before submitting.

## Running the solvers

Python 3 only, no packages. Disk-image solvers expand 1–1.5 GB to a temp file and delete it; pass an already expanded image as the first argument to skip that. `common/` holds the shared AES and FAT32 code. Some challenge files are deliberately malicious-looking — only run them in a disposable VM.

## On the scoreboard, but no files supplied

| Name | Category | Points |
|---|---|---|
| Eid Breach | forensics | 350 |
| NCSA: Ghost in the Gradebook | forensics | 350 |
| BLACK ICE | forensics | 281 |
| Recycle Day | forensics | 281 |
