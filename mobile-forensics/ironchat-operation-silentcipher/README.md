# IronChat: Operation SilentCipher

> custom android chat app. rebuild the message chain from a userdata image: deleted wal frames, keystore stuff, out of order ratchet.

`mobile-forensics`  ·  `500 pts`  ·  `open`

not solved, carved everything but never cracked the keygen.

## how i did it

1. carved 8 encrypted records, the gesture lock 1-5-9-6-3-2, and the audio token SPECTRO_8D3E.
2. threw several hundred thousand key combos at chacha20/aes/blake2s oracles, all failed.

no flag on this one yet.

## watch out for

both visible hex string flags are decoys.

## notes

the apps .so in the image is just text labels, no real code, so the keygen has to be inferred. image sha256 matches the platform value. best untried leads: blake2s with salt/person params, and reversing the ollvm flattened code.

## files

`userdata.img.xz`
