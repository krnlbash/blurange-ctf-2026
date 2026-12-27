# Emailulululululululululu

| | |
|---|---|
| Category | forensics |
| Points | 220 |
| Author | Zero-Day_Abdul (Abdul Rehman) |
| Status | REPRODUCED |
| Flag | `CTF{4dv4nc3d_3m41l_f0r3ns1cs}` |

## Challenge

An invoice email with forged headers and a buried payload.

## Solution

1. MD5 the Message-ID (without angle brackets). Use the 32-character hex digest as ASCII: that is the AES-256 key.
2. Take the IV from `X-Mail-Routing`: `MailRouteInfo001`.
3. Take the ciphertext from the `/Creator` field of the attached PDF.
4. Decrypt with AES-CBC.

Run `python solve.py` (Python 3, no packages).

## Traps

Using the 16 raw MD5 bytes as the key fails. The time gap between hops is not needed.

## Notes

Message-ID: `20250428041430.1B9C3A7E44@micros0ft-support.com`. The file produces `CTF{...}`; see CONFLICTS.md.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `suspicious_email.eml` | 3765 | `7585f1dc65c6f5b7b57fbf038a6dbb54e3294e97d036bc1022150d472d3d5670` |
