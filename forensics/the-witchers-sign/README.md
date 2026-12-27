# The Witcher's Sign

| | |
|---|---|
| Category | forensics |
| Points | 500 |
| Author | tomcatfisher |
| Status | AUTHOR FLAG ONLY |
| Flag | `BluRange{ziREaeL_cUts_t0mc@t}` |

## Challenge

Find a hidden medallion in a Kali Linux live image and recover its inscription.

## Solution

1. Extract `filesystem.squashfs` from the ISO and find the custom tool `hexenwerk`.
2. Its hidden `--attune` mode derives keys from the media ID, a planted file and an embedded salt.
3. Reimplement its small VM offline to decrypt both flag halves.
4. Full walkthrough in `reference/The_Witchers_Sign_Writeup.md`.

## Traps

`BluRange{silver_is_not_the_answer}` is the debugger decoy.

## Notes

The ISO was not supplied. The author checklist says the writeup solver was not yet run with constants from the binary.

## Files

The challenge file was not supplied.
