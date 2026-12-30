# BlackBanshee

forensics, 500 pts, by Impulse.
flag: didn't get it.
not solved. i only extracted and verified the archive.

## the gist

linux core dump plus a windows minidump from the same implant. neither host alone has enough to unlock the payload.

## how i did it

1. verified the zip against the sha256.
2. pulled the two seeds from the core registers and mapped the slab heap. plain xor / lsb / prng-xor all failed.
3. see reference/ANALYSIS_NOTES.md for where i stopped.

## watch out for

BluRange{m3mw0rk3r_h34p_s3gm3nt_c0r3_dump_v4l1d} in implant.core is a decoy, and the notes describe a second one.

## notes

scoreboard shows this unsolved. leads left: the 8 exit codes, the windows PEB data, an 8-slab permutation from the audit jitter, and a structured column from slab 256 up.

## files

`blackbanshee.zip`, `blackbanshee.zip.sha256`
