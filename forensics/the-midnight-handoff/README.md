# The Midnight Handoff

> fat32 disk with two competing handoff stories. recover the approved deleted packet.

`forensics`  ·  `220 pts`  ·  `solved`

## how i did it

1. volume starts at sector 2048.
2. FINAL.DOCX gives family CINDER, BATCHES.XLSX approves batch 2704, ROSTER.DOCX gives operator EL3.
3. SEAL.DOCX says the password is FAMILY-BATCH-OPERATOR, so CINDER-2704-EL3.
4. decrypted the deleted $R9F2B7C (pbkdf2-sha256 180000 rounds, aes-256-gcm, aad BRS1). its a zip with the receipt.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{r3cycl3d_tru7h_surv1v3s}`

</details>

## watch out for

three fake desktop flags. the superseded draft uses family SPARROW.

## notes

image sha256 matches the platform value, and the gcm tag verifies so i knew the password was right.

## files

`Midnight_Handoff.img.xz`
