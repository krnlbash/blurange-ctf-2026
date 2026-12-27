# The Blind Bandit

| | |
|---|---|
| Category | steganography |
| Points | 310 |
| Author | tomcatfisher / fishertomcat (Syed Nayalish bundle) |
| Status | AUTHOR FLAG ONLY |
| Flag | `BluRange{i_am_tHe_grEatest_eArthbEnder}` |

## Challenge

"I don't need eyes to see what others miss." Toph Beifong has buried something under the rubble.

## Solution

1. The image EXIF Artist field is `blindbandit`.
2. `steghide extract -sf ba_sing_se_chronicles.jpg -p blindbandit`
3. `base64 -d` the extracted file.

## Traps

The JPEG comment `BlueRange{i_Am_an_eArthBinder}/` and the Author field `tWinkle_t0e$` are decoys.

## Notes

The extracted file yields `BlueRange{...}`; the platform wants `BluRange{...}`. The writeup header says `flag{...}`. Not re-run here (no steghide available).

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `ba_sing_se_chronicles.jpg` | 191269 | `1b50817f6ffefc2ed021a00451d86fe55c5bd25056af5e48bba088b3bd61b23e` |
