# The Midnight Handoff

forensics, 220 pts, by Umer.
flag: `BluRange{r3cycl3d_tru7h_surv1v3s}`

## the gist

fat32 disk with two competing handoff stories. recover the approved deleted packet.

## how i did it

1. volume starts at sector 2048.
2. Elena's FINAL.DOCX gives family CINDER, BATCHES.XLSX approves batch 2704, ROSTER.DOCX gives operator EL3.
3. SEAL.DOCX says the password is FAMILY-BATCH-OPERATOR, so CINDER-2704-EL3.
4. decrypted the deleted $R9F2B7C (pbkdf2-sha256 180000 rounds, aes-256-gcm, aad BRS1). it's a zip with the receipt.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

three fake desktop flags. Noah's superseded draft uses family SPARROW.

## notes

image sha256 matches the platform value, and the gcm tag verifies so i know the password is right.

## files

`Midnight_Handoff.img.xz`
