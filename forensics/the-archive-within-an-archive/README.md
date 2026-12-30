# The Archive Within an Archive

forensics, 234 pts, by Afham.
flag: `BluRange{d3l3t3d_vhd_n3st3d_c0ld_st0r4g3}`

## the gist

retired virtual disk got deleted off an archive volume. find the one approved release token.

## how i did it

1. RESTORE.docx says use family ORBIT, release 742C.
2. recovered the deleted $R44BC2A, which is COLDSTORE_742C.vhd.
3. inside it RELEASE_ORDER.docx gives operator L9, and CAPSULE_742C.vhd is another nested disk.
4. recovered the deleted $R1C4D89 from the capsule. its sha256 matches APPROVED_SHA256.txt.
5. decrypted it with ORBIT-742C-L9, same envelope as Midnight Handoff.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

four fake flags, the superseded 742B disk, and revoked operator code R2.

## notes

same sealing scheme as Midnight Handoff. wrote a small fat32 parser since sleuthkit couldn't read the nested vhds.

## files

`Archive_Within_Archive.img.xz`
