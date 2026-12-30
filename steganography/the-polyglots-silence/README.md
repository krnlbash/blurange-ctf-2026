# The Polyglot's Silence

> a transmission.pdf that wont open anywhere.

`steganography`  ·  `not recorded`  ·  `solved`

## how i did it

1. its actually a jpg with a pdf signature.
2. the sentence at the end has zero-width chars hidden in it: U+200B is 0, U+200C is 1.
3. binary to ascii, base64 decode, then rot13.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{Z3r0_W1dth_1s_Tricky_St3g0}`

</details>

## files

`transmission.pdf`
