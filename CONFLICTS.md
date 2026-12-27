# Conflicts and gaps

Sources: the organiser exports (parts 1–3 plus the 12-challenge export), the author bundles, the challenge files, and scoreboard screenshots from 23 October 2026. Where an export says the platform accepted or rejected a flag, that comes from the user's own record of submitting it.

## Resolved

| Topic | Disagreement | Decision |
|---|---|---|
| The Lost Executive | Place name with spaces vs underscores | Underscores. The spaced form was rejected on the platform; `BluRange{37.7749,-122.4194,Microsoft_Reactor_San_Francisco}` was accepted. |
| The Fake Root | Which capture, and which MAC | `phantom_root.pcap` is the live file; `DE:AD:BE:EF:13:37` floods priority 0. The platform accepted the bare uppercase MAC `BluRange{DE:AD:BE:EF:13:37}`; wrapped and lowercase forms were rejected. The author bundle's `fake_root.pcap` is a different, older file (`AA:BB:CC:11:22:33`, `CTF{...}`). |
| Challenge titles | Bundle names vs platform titles | Platform titles win: "Exfil by DNS" is **Pikachuuuuuuuuuuuu!**, "Covert Channel" is **Samz Traffic**, "Signal Among Static" is **Sam is FISHING!**, "Traces in the Noise" is **Samz LOGS**. Folder slugs keep the descriptive name; each README notes the bundle name. |
| AetherVault | Export: unsolved, maybe unsolvable | Solved. A re-issued image (downloaded two days after the first) carries the key-derivation source. Every table MAC, chunk MAC and CRC verifies and the tar unpacks. |
| Azula's Trial | Writeup text `tHe_aVatAr` vs program output `tHe-aVatAr` | Hyphen. The author's own final screenshot shows it. |
| Samz Traffic / Samz LOGS | Both writeups give `BluRange{d@ta_exf1ltr@t1i0n}` | Correct for Samz Traffic (the FTP password decodes to it). The Samz LOGS writeup flag is the copy-paste error; its file decodes to `BluRange{l0g_@nalys1s}`. |
| The Blind Bandit | `flag{...}` header vs `BlueRange{...}` output | The output wins; the JPEG comment is a decoy. |
| Araska Netrunner | Export recorded only stages 1–2 | All four stages and the bonus re-derived. Stage 4, `r00t_0f_all_3vil`, is the accepted final flag; the platform also takes `BlueRange{...}` or the bare value. |
| The Deleted Evidence | Two different images | The platform image is in `files/`; the bundle image and its `CTF{...}` flag are reference only. |
| Points | Export values vs scoreboard | Scoreboard values for the forensics challenges it shows; export values (as-seen) for the rest. |
| The Witcher's Sign | Writeup says Misc | Scoreboard lists it under forensics. |
| Polyglot PNG | Writeup says the ZIP needs a password | The supplied file is not encrypted; the password is not needed. |

## Unresolved

### Flag prefix
The platform format is `BluRange{...}`, but these files produce something else and the accepted form was not recorded.

| Challenge | Files produce | Other sources |
|---|---|---|
| Ghost in the Shell | `BlueRange{...}` | Export and author guide say `BluRange{...}` |
| Emailulululululululululu | `CTF{...}` | Generator script says `BlueRange{...}`; platform text asks for `BluRange{...}` |
| Logluguluguluuuuu | `CTF{...}` | Same |
| Polyglot PNG | `CTF{...}` | Generator script says `BlueRange{...}` |
| Azula's Trial | `BlueRange{...}` | Export quotes a supplied `BluRange{...}` version |
| The Blind Bandit | `BlueRange{...}` | Writeup header says `flag{...}` |

### Flags not known
- **The Phantom Artifact:** two bytes of the stored text are damaged. The export guesses a repaired flag; not used here.
- **The Deleted Evidence:** only `PHANTOM_2026` was found. Accepted flag not recorded.
- **The Malicious Attachment:** `malicious_attachment.eml` was never supplied; nothing could be checked and the folder has no file.
- **IronChat, BlackBanshee:** no solution in any source.
- **Operation Phish-Hook:** the malware family `agenttesla` is the author's answer and could not be checked offline.

### Solved on the scoreboard, but no solution here
The scoreboard shows krnlbash with 41 solves, including The Phantom Artifact, The Deleted Evidence and The Malicious Attachment; every category except forensics is fully ticked, which implies IronChat too. No accepted flag for these is in any export.

### Authors
- **The Archive Within an Archive:** credited to Afham in the export; the sealing scheme is identical to The Midnight Handoff (Umer). Neither has an author bundle.
- **tomcatfisher / fishertomcat:** the Syed Nayalish bundle uses both spellings.

### Points
Several challenges have no recorded points, and the export values are "as seen at paste time", before end-of-event decay. AetherVault, BlackBanshee, The Phantom Artifact and The Witcher's Sign have a base value of 500; the scoreboard shows their decayed values.

### Files that could not be placed
- Umer's `suspicious.pcap` bundle: no description, writeup or flag. Not included.

### Not supplied
`malicious_attachment.eml`, `witchers-sign.iso`, and any files for the four scoreboard challenges listed in the README.

## Left out on purpose
- Private replies from the IronChat and Azula authors quoted in the exports and in local notes.
- Unconfirmed flag guesses, except where a README explicitly labels one as a guess.
