# The Witcher's Sign

forensics, 500 pts, by tomcatfisher.
flag: `BluRange{ziREaeL_cUts_t0mc@t}`
flag is from the author writeup, i didn't rebuild it (no iso).

## the gist

hidden medallion inside a kali live iso, recover the inscription.

## how i did it

1. pull filesystem.squashfs out of the iso and find the custom tool hexenwerk.
2. its hidden --attune mode builds keys from the media id, a planted file and an embedded salt.
3. reimplement its little vm offline to decrypt both flag halves.
4. full walkthrough is in reference/.

## watch out for

BluRange{silver_is_not_the_answer} is the debugger decoy.

## notes

the iso was never uploaded. the author's own checklist admits the solver wasn't run end to end with real constants yet.

## files

challenge file wasnt supplied. author material is in reference/.
