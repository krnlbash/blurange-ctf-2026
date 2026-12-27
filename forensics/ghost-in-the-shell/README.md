# Ghost in the Shell

| | |
|---|---|
| Category | forensics |
| Points | 212 |
| Author | Saniya Arshad |
| Status | REPRODUCED |
| Flag | `BlueRange{m3m0ry_d0mp_4rt1f4ct5_r3v34l_4ll}` |

## Challenge

Reconstruct a Windows XP compromise from Volatility output, registry dumps, strings and a timeline.

## Solution

1. `volatility_cmdliine.txt` shows `svch0st.exe ... -s 0x41`.
2. `registry_run_keys.txt` holds an encoded value under `...\Extensions\BlueKey`.
3. Base64-decode it and XOR every byte with `0x41`.

Run `python solve.py` (Python 3, no packages).

## Traps

`FLAG{nice_try_but_no}`, `FLG{NOT_THIS_ONE_CHIEF}`, the `ENCODED_FLAG` string, and a wrong in-file hint pointing at the `-k` argument.

## Notes

The platform files are a reworked set. The author bundle in `reference/author-bundle` leaks the flag in plain text and uses `BluRange{...}`.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `HTTP Session Reconstruction.txt` | 647 | `324a687a68b833321262117176da337a4e22416df4561a777f12cb8f9d169033` |
| `Registery_Hive.txt` | 899 | `be0a0e568faf4a7c1b5a0f6e6ed768e606823d5b733269eabdb39761fa10d32b` |
| `Timeline2.txt` | 478 | `7bcaad8c2966d2673f845db5a7a721a01e9a84c4137c1e684b22f21f842a9b4d` |
| `pcap_http_log.txt` | 1278 | `3825d58ad80f107393c9232775c4bac1c5bc4841a0ad28c927dcdc2185710f1e` |
| `registry_run_keys.txt` | 1401 | `24b8502903ed7f0965ae3a001ec24b91d3ac9bbcfbba39c94f4c006ec7d995fc` |
| `strings_suspicious.txt` | 1072 | `5727f3cbbc8fc9e93d46e6b27c89cbbc8e7605b56060299303101069e6dec906` |
| `strings_svch0st.txt` | 397 | `ba89e999d409e227792002f1cd3aa88f945ec7228c7a47c2bfda76107aa9a8d1` |
| `timeline.txt` | 1753 | `9f54f204c88f7d5c34f5c9e6093996d15fea3b07423da5bb44ad09019b564ded` |
| `volatility_cmdliine.txt` | 216 | `06fb28ff99275d9b0c1d4fae12c044eea9a902e29f1d092b0baf1b3286624d74` |
| `volatility_cmdline.txt` | 496 | `339cfbfffdf0dc1ea64c25f873ee60f328c28567cebad873b059b20149034502` |
| `volatility_malfind.txt` | 1320 | `a2715707b075457a8d3f0b75e857283929cd3e2ba42d66985429eff7852d1824` |
| `volatility_netscan.txt` | 976 | `bb87ff141a7d45f785143b52fb5e39eb123baa2a444b99bc305457828a1dd565` |
| `volatility_pslist.txt` | 2047 | `197a2215951b8236d3b641b496684c5238aeb10ffa8cf697f582bd92e07cd2a0` |
