# The Phantom Artifact

forensics, 240 pts, by Muhammad Bin Yousaf.
flag: didn't get it.
the stored flag is damaged, so i'm not submitting a guess.

## the gist

ntfs image, data hidden in place not deleted.

## how i did it

1. found an alternate data stream, syslog.txt:secret.dat.
2. reversed the text and base64 decoded it.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

backup_archive.dat is ~1gb of zeros, ignore it.

## notes

it decodes to BluRange{P4rt_1\xd2 4d5_1n_7h3_h1dnt}. two bytes are corrupt so the real flag isn't clean. not guessing it here. image sha256 matches the platform value.

## files

`Challenge1_DeadDrop.vhd.xz`
