# BlackBanshee

> linux core dump plus a windows minidump from the same implant. neither host alone has enough to unlock the payload.

`forensics`  ·  `500 pts`  ·  `open`

not solved, only got partway.

## how i did it

1. verified the zip against the sha256 and extracted everything.
2. pulled the two seeds from the core registers and mapped the slab heap, but xor, lsb and prng-xor all came up empty.

no flag on this one yet.

## watch out for

the token in implant.core is a decoy, and theres a second decoy in the stego layer.

## notes

leads left: the 8 exit codes, the windows PEB data, an 8-slab permutation from the audit jitter, and a structured column from slab 256 up.

## files

`blackbanshee.zip`, `blackbanshee.zip.sha256`
