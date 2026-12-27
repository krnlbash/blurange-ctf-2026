# The Midnight Handoff

| | |
|---|---|
| Category | forensics |
| Points | 220 |
| Author | Umer |
| Status | REPRODUCED |
| Flag | `BluRange{r3cycl3d_tru7h_surv1v3s}` |

## Challenge

A FAT32 workstation export holds two competing handoff histories. Recover the approved, deleted packet.

## Solution

1. The volume starts at sector 2048.
2. Elena's `FINAL.DOCX` gives family `CINDER`; `BATCHES.XLSX` approves batch `2704`; `ROSTER.DOCX` gives operator `EL3`.
3. `SEAL.DOCX` sets the password as FAMILY-BATCH-OPERATOR: `CINDER-2704-EL3`.
4. Decrypt the deleted `$R9F2B7C` (PBKDF2-SHA256 x180000, AES-256-GCM, AAD `BRS1`). The plaintext is a ZIP with the receipt.

Run `python solve.py` (Python 3, no packages).

## Traps

Three fake flags; Noah's superseded draft uses family `SPARROW`.

## Notes

Image SHA-256 matches the platform value. The GCM tag verifies.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `Midnight_Handoff.img.xz` | 201312 | `2d4d3d73856102158329e7e71ed7d7a94f91238da8d48beb2709c389844c1e03` |
