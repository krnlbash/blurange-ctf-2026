# The Polyglot's Silence

steganography, not recorded, by Saniya Arshad.
flag: `BluRange{Z3r0_W1dth_1s_Tricky_St3g0}`

## the gist

a transmission.pdf that won't open anywhere.

## how i did it

1. it's actually a jpg with a pdf signature.
2. the sentence at the end has zero-width chars hidden in it: U+200B is 0, U+200C is 1.
3. binary to ascii, base64 decode, then rot13.

theres a script: `python solve.py` (python 3, no installs).

## notes

platform title not recorded.

## files

`transmission.pdf`
