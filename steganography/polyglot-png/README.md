# Polyglot PNG

> corrupted looking png, answer is hidden where nobody looks.

`steganography`  ·  `not recorded`  ·  `solved`

## how i did it

1. read the png chunks, the zTXt chunk has the password z1pp3d_s3cr3t_k3y.
2. theres a zip appended after IEND. pull secret.txt out.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`CTF{p0lygl0t_png_m4st3r}`

</details>

## watch out for

the header has fake dimensions and a fake crc to make it look broken.

## notes

the zip in the file isnt actually encrypted so you dont even need the password. file gives CTF{...}. see CONFLICTS.md.

## files

`evidence.png`
