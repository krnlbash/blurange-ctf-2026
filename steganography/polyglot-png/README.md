# Polyglot PNG

steganography, not recorded, by Zero-Day_Abdul (Abdul Rehman).
flag: `CTF{p0lygl0t_png_m4st3r}`

## the gist

corrupted looking png, answer is hidden where nobody looks.

## how i did it

1. read the png chunks, the zTXt chunk has the password z1pp3d_s3cr3t_k3y.
2. there's a zip appended after IEND. pull secret.txt out.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

the header has fake dimensions and a fake crc to make it look broken.

## notes

platform title not recorded. the zip in the file isn't actually encrypted so you don't even need the password. file gives CTF{...}. see CONFLICTS.

## files

`evidence.png`
