# Ghost in the Shell

forensics, 212 pts, by Saniya Arshad.
flag: `BlueRange{m3m0ry_d0mp_4rt1f4ct5_r3v34l_4ll}`

## the gist

pile of volatility output from a win xp box. find the malware and the flag.

## how i did it

1. volatility_cmdliine.txt has svch0st.exe with -s 0x41.
2. registry_run_keys.txt has an encoded value under the BlueKey extension.
3. base64 decoded it then xored every byte with 0x41. flag.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

FLAG{nice_try_but_no}, FLG{NOT_THIS_ONE_CHIEF}, the ENCODED_FLAG string, and an in-file hint that points at the -k value (wrong). all decoys.

## notes

the live files are reworked. the author's own bundle (in reference/author-bundle) just leaks the flag in plaintext and uses BluRange.

## files

`HTTP Session Reconstruction.txt`, `Registery_Hive.txt`, `Timeline2.txt`, `pcap_http_log.txt`, `registry_run_keys.txt`, `strings_suspicious.txt`, `strings_svch0st.txt`, `timeline.txt`, `volatility_cmdliine.txt`, `volatility_cmdline.txt`, `volatility_malfind.txt`, `volatility_netscan.txt`, `volatility_pslist.txt`
