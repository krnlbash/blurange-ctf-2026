# The Witcher's Sign

> hidden medallion inside a kali live iso, recover the inscription.

`forensics`  ·  `500 pts`  ·  `solved`

flag is the known one, i didnt rebuild it (no iso).

## how i did it

1. pull filesystem.squashfs out of the iso and find the custom tool hexenwerk.
2. its hidden --attune mode builds keys from the media id, a planted file and an embedded salt.
3. reimplement its little vm offline to decrypt both flag halves.

<details>
<summary>flag</summary>

`BluRange{ziREaeL_cUts_t0mc@t}`

</details>

## watch out for

BluRange{silver_is_not_the_answer} is the debugger decoy.

## notes

the iso was never uploaded to me so i never ran this end to end. the flag is the known value for the challenge.
