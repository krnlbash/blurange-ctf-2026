# Ghost in the Shell

> pile of volatility output from a win xp box. find the malware and the flag.

`forensics`  ·  `212 pts`  ·  `solved`

## how i did it

1. volatility_cmdliine.txt has svch0st.exe with -s 0x41.
2. registry_run_keys.txt has an encoded value under the BlueKey extension.
3. base64 decoded it then xored every byte with 0x41. flag.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BlueRange{m3m0ry_d0mp_4rt1f4ct5_r3v34l_4ll}`

</details>

## watch out for

FLAG{nice_try_but_no}, FLG{NOT_THIS_ONE_CHIEF}, the ENCODED_FLAG string, and an in-file hint pointing at the -k value. all decoys.

## notes

the files youre given are a reworked set with the flag split up. an earlier version just had it in plaintext.

## files

`HTTP Session Reconstruction.txt`, `Registery_Hive.txt`, `Timeline2.txt`, `pcap_http_log.txt`, `registry_run_keys.txt`, `strings_suspicious.txt`, `strings_svch0st.txt`, `timeline.txt`, `volatility_cmdliine.txt`, `volatility_cmdline.txt`, `volatility_malfind.txt`, `volatility_netscan.txt`, `volatility_pslist.txt`
