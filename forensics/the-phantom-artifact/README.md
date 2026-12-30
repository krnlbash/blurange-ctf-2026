# The Phantom Artifact

> ntfs image, data hidden in place not deleted.

`forensics`  ·  `240 pts`  ·  `partial`

the stored flag is damaged so im not guessing.

## how i did it

1. found an alternate data stream, syslog.txt:secret.dat.
2. reversed the text and base64 decoded it.

run it: `python solve.py` (python 3, nothing to install).

no flag on this one yet.

## watch out for

backup_archive.dat is ~1gb of zeros, ignore it.

## notes

it decodes to BluRange{P4rt_1\xd2 4d5_1n_7h3_h1dnt}. two bytes are corrupt so the real flag isnt clean. not guessing it. image sha256 matches the platform value.

## files

`Challenge1_DeadDrop.vhd.xz`
