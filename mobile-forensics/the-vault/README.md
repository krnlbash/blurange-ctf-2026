# The Vault

> android app db, encrypted sync payload, key is scattered across a telemetry table.

`mobile-forensics`  ·  `321 pts`  ·  `solved`

## how i did it

1. decompressed vault.db. the AppCache table is ~1gb of base64 zeros, just padding, ignore it.
2. offline_sync_queue has one row: sync_payload is 48 bytes base64, device_fingerprint hex decodes to the iv 1234567890123456.
3. in fcm_analytics, only 4 app_background_sync rows have trace_addr that decodes to real text. those are the key pieces.
4. joined by id: this + isav + erys + ecre = thisisaverysecre, 16 bytes so aes-128.
5. aes-128-cbc decrypt the payload, strip padding, flag.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{4ndr01d_k3y_5h4r1ng_1s_br0k3n}`

</details>

## watch out for

a few hex trace_addr values in telemetry_ping rows decode to garbage. decoys.

## notes

db sha256 matches the challenge value.

## files

`vault.db.xz`
