# The Vault

| | |
|---|---|
| Category | mobile-forensics |
| Points | 321 |
| Author | Saniya Arshad |
| Status | REPRODUCED + platform-accepted |
| Flag | `BluRange{4ndr01d_k3y_5h4r1ng_1s_br0k3n}` |

## Challenge

An Android app database holds an encrypted sync payload; the key is scattered across a telemetry table.

## Solution

1. Decompress `vault.db` (the `AppCache` table is ~1 GB of base64 zeros used only as padding).
2. `offline_sync_queue` has one row: `sync_payload` is 48 bytes of base64, `device_fingerprint` hex-decodes to the 16-byte IV `1234567890123456`.
3. In `fcm_analytics`, the four `app_background_sync` rows whose `trace_addr` decodes to printable text are the key fragments.
4. Joined by id: `this`+`isav`+`erys`+`ecre` = `thisisaverysecre` (16 bytes -> AES-128-CBC).
5. AES-128-CBC decrypt the payload and strip PKCS7 padding.

Run `python solve.py` (Python 3, no packages).

## Traps

Three hex `trace_addr` values in `telemetry_ping` rows decode to garbage.

## Notes

Platform-accepted (321 points). SHA-256 of the decompressed db matches the challenge value.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `vault.db.xz` | 1078876 | `bba755a9d2e9f34e359479f34c1f82d9b51fd5c082d80ae555c7b75205fff885` |
