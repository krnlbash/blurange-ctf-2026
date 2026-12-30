# The Blind Bandit

steganography, 310 pts, by tomcatfisher / fishertomcat (Syed Nayalish bundle).
flag: `BluRange{i_am_tHe_grEatest_eArthbEnder}`
author steps, no steghide on this box so i didn't rerun it.

## the gist

toph buried something in a jpg.

## how i did it

1. exiftool, the Artist field is blindbandit.
2. steghide extract -sf ba_sing_se_chronicles.jpg -p blindbandit.
3. base64 decode the extracted file.

## watch out for

the jpeg comment BlueRange{i_Am_an_eArthBinder}/ and the Author field tWinkle_t0e$ are both decoys.

## notes

the extracted file gives BlueRange, platform wants BluRange. writeup header says flag{...}. see CONFLICTS.

## files

`ba_sing_se_chronicles.jpg`
