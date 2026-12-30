# Sam is FISHING!

> phishing email, the flag is hidden in the link.

`forensics`  ·  `170 pts`  ·  `solved`

## how i did it

1. opened the .txt and grabbed the session= value from the url.
2. base64 decoded it, got more junk not the flag.
3. ran that through base45 and out came the flag.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{do_n0t_clic1k_m@lic10us_ema1l5}`

</details>

## watch out for

the token= value decodes to `}This is not the flag}`. ignore it.

## files

`Samz_PHISH.txt`
