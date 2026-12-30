# Emailulululululululululu

forensics, 220 pts, by Zero-Day_Abdul (Abdul Rehman).
flag: `CTF{4dv4nc3d_3m41l_f0r3ns1cs}`

## the gist

invoice email, forged headers, encrypted payload buried in it.

## how i did it

1. md5 of the Message-ID (no angle brackets). used the 32 char hex digest as ascii, that's the aes-256 key.
2. iv is the base64 in X-Mail-Routing, decodes to MailRouteInfo001.
3. ciphertext is in the /Creator field of the attached pdf.
4. aes-cbc decrypt.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

using the raw 16 md5 bytes as the key fails. the hop time gap is a red herring.

## notes

the file gives CTF{...}. the platform wanted BluRange, see CONFLICTS.

## files

`suspicious_email.eml`
