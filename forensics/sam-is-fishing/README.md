# Sam is FISHING!

forensics, 170 pts, by SamE3R_Az@m (Sameer Azam).
flag: `BluRange{do_n0t_clic1k_m@lic10us_ema1l5}`

## the gist

phishing email, the flag is hidden in the link.

## how i did it

1. opened the .txt, grabbed the session= value from the url.
2. base64 decoded it. got more junk, not the flag.
3. ran that through base45 and out came the flag.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

the token= value decodes to `}This is not the flag}`. ignore it.

## notes

author bundle calls this one Signal Among Static, same file.

## files

`Samz_PHISH.txt`
