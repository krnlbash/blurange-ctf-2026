# IronChat: Operation SilentCipher

mobile-forensics, 500 pts, by Impulse.
flag: didn't get it.
not solved. carved everything, never cracked the key derivation.

## the gist

custom android chat app. rebuild the message chain from a userdata image: deleted wal frames, keystore stuff, out of order ratchet.

## how i did it

1. carving notes are in reference/. 8 encrypted records, gesture lock 1-5-9-6-3-2, audio token SPECTRO_8D3E.
2. several hundred thousand key combos against chacha20/aes/blake2s oracles, all failed.

## watch out for

both visible hex string flags are decoys.

## notes

the app's .so in the image is just text labels, no actual code, so the keygen has to be inferred. image sha256 matches the platform value. best untried leads: blake2s with salt/person params, and reversing the ollvm flattened code.

## files

`userdata.img.xz`
