# Emailulululululululululu

> invoice email, forged headers, encrypted payload buried in it.

`forensics`  ·  `220 pts`  ·  `solved`

## how i did it

1. md5 of the Message-ID (no angle brackets). used the 32 char hex digest as ascii, thats the aes-256 key.
2. iv is the base64 in X-Mail-Routing, decodes to MailRouteInfo001.
3. ciphertext is in the /Creator field of the attached pdf.
4. aes-cbc decrypt.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`CTF{4dv4nc3d_3m41l_f0r3ns1cs}`

</details>

## watch out for

using the raw 16 md5 bytes as the key fails. the hop time gap is a red herring.

## notes

the file gives CTF{...} but the platform wanted BluRange. see CONFLICTS.md.

## files

`suspicious_email.eml`
