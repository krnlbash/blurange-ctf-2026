# The Blind Bandit

> toph buried something in a jpg.

`steganography`  ·  `310 pts`  ·  `solved`

known steps, no steghide on this box so i didnt rerun it.

## how i did it

1. exiftool, the Artist field is blindbandit.
2. steghide extract -sf ba_sing_se_chronicles.jpg -p blindbandit.
3. base64 decode the extracted file.

<details>
<summary>flag</summary>

`BluRange{i_am_tHe_grEatest_eArthbEnder}`

</details>

## watch out for

the jpeg comment BlueRange{i_Am_an_eArthBinder}/ and the Author field tWinkle_t0e$ are both decoys.

## notes

the extract gives BlueRange, platform wants BluRange, and the writeup header even says flag{...}. see CONFLICTS.md.

## files

`ba_sing_se_chronicles.jpg`
