# AetherVault: Protocol Zero

| | |
|---|---|
| Category | forensics |
| Points | 234 |
| Author | Impulse |
| Status | REPRODUCED |
| Flag | `BluRange{kRun0s_chUnk_d3fr4gm3nt_c0rr3l4t10n_9a4f2e}` |

## Challenge

A failed node left a disk in a proprietary scattered container format. Recover the cryptographically verified record.

## Solution

1. Use the re-issued image. It differs from the first only in 8 KB at `0x8c01000`, a fragment of the recovery source `aether_recov.c`.
2. Superblock at `0x271400`: IV `AVLT_ZERO_IV_98A`, 20-entry table at `0x271c00`, table HMAC.
3. key_a: `AETHR_NODE_07XZ9` through the 256-byte S-box stored just before it. key_b: RAX and RBX from the kernel oops text.
4. Master key = HMAC-SHA256(key_a, key_b + `AETHER_KDF_STAGE1`); it verifies the table MAC.
5. AES-256-CTR the table, keep the 16 live entries, check each chunk MAC, undo the byte mixing, check each CRC.
6. Join by sequence and AES-256-CTR with SHA-256(key_a + key_b + `AETHER_PROTOCOL_ZERO_PAYLOAD`). The result is a tar with `vault_secret.txt`.

Run `python solve.py` (Python 3, no packages).

## Traps

Two hex-string flags on the disk are decoys.

## Notes

Base value 500; the scoreboard shows 234 after decay. The export records this as unsolved; it is solved here. `aethervault.raw.xz` is release 1 (its hash matches the platform description); `aethervault-reissue.raw.xz` was downloaded two days later and carries the key derivation.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `aethervault-reissue.raw.xz` | 1236108 | `af0be822441b09466cf46f3bd6216326eb1698da2f88399c614a5a534b1a33a9` |
| `aethervault.raw.xz` | 1234308 | `3690e3bee9569fff1bb7934f351b77826c58d17917af430d397602e7af99db28` |
