# IronChat: Operation SilentCipher

| | |
|---|---|
| Category | mobile-forensics |
| Points | 500 |
| Author | Impulse |
| Status | NOT SOLVED HERE |
| Flag | not recorded |

## Challenge

Rebuild the message chain of a custom Android chat app from a userdata image: deleted WAL frames, keystore material, an out-of-order ratchet.

## Solution

1. Carving and structure notes are in `reference/`: eight encrypted records, gesture lock `1-5-9-6-3-2`, audio token `SPECTRO_8D3E`.
2. No decryption was achieved.

## Traps

Both visible hex-string flags are decoys.

## Notes

The app library in the image contains only text labels, no code. Image SHA-256 matches the platform value.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `userdata.img.xz` | 218208 | `40c72bc07b486cd780ae327f53e9b758bf0bce0781460a9cf7c82a5caf877941` |
