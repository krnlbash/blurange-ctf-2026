# The Deleted Evidence

forensics, 202 pts, by Umer.
flag: didn't get it.
got PHANTOM_2026 out of it but never a real flag.

## the gist

seized ext2 image, recover whatever's hidden.

## how i did it

1. decompressed the image (volume EVIDENCE_DISK).
2. the comment in vacation.jpg and the unallocated space both just say PHANTOM_2026.

## notes

the author bundle uses a totally different image whose flag is CTF{d1sk_f0r3ns1cs_m4st3r}. that flag belongs to the bundle image, not this one. accepted flag for the live one wasn't recorded.

## files

`phantom_disk.img.gz`
