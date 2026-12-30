# AetherVault: Protocol Zero

> dead node, disk in a custom scattered container format. recover the real record, everything else is decoys.

`forensics`  ·  `234 pts`  ·  `solved`

## how i did it

1. use the reissued image. it only differs from the first by 8kb at 0x8c01000, which is a chunk of the recovery source aether_recov.c. that file hands you the whole scheme.
2. superblock at 0x271400: iv AVLT_ZERO_IV_98A, 20 entry table at 0x271c00, table hmac.
3. key_a is AETHR_NODE_07XZ9 run through the 256 byte s-box sitting right before it. key_b is RAX and RBX from the kernel oops text.
4. master key = hmac-sha256(key_a, key_b + AETHER_KDF_STAGE1). it verifies the table mac so i knew it was right.
5. aes-256-ctr the table, keep the 16 live entries, check each chunk mac, undo the byte mixing (rol3 then xor), check each crc.
6. join by sequence and aes-256-ctr with sha256(key_a + key_b + AETHER_PROTOCOL_ZERO_PAYLOAD). out comes a tar with vault_secret.txt.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{kRun0s_chUnk_d3fr4gm3nt_c0rr3l4t10n_9a4f2e}`

</details>

## watch out for

two hex string flags seeded on the disk are fake.

## notes

i had this down as unsolvable at first. the reissued image basically leaked the keygen. every mac and crc verifies. base value is 500, scoreboard shows 234 after decay.

## files

`aethervault-reissue.raw.xz`, `aethervault.raw.xz`
