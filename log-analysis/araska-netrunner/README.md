# Araska Netrunner

| | |
|---|---|
| Category | log-analysis |
| Points | 321 |
| Author | tomcatfisher / fishertomcat (Syed Nayalish bundle) |
| Status | REPRODUCED |
| Flag | `BluRange{r00t_0f_all_3vil}` |

## Challenge

Four chained stages: each answer is the XOR key for the next locked file. The accepted flag is stage 4. See `files/CHALLENGE_BRIEF.txt`.

## Solution

1. Key for each file: first 8 hex chars of MD5(previous answer), repeating 4-byte XOR.
2. Stage 1 `auth_spray.log`: `PS1_enc`, Base64 then ROT13 -> `ph4ntom_j4ck`.
3. Stage 2 `lateral_move.json`: `proto_ref` (hex), `delimiter_check` (ASCII), `debug_ref` (Base64, reversed) -> `T1021.004`.
4. Stage 3 `persistence`: three attack-window `frag-id` values -> `cr0n_gh0st`.
5. Stage 4 `privesc`: `debug_offset` (hex), `perm_seq` (ASCII), sudoers `ref` (Base64) -> `r00t_0f_all_3vil`.
6. Bonus: three `sys_marker` bytes spell `404` -> `BlueRange{404_but_not_forgotten}`.

Run `python solve.py` (Python 3, no packages).

## Traps

Decoys: session token `s1lv3rh4nd_r0se`, `judy_A_ins1der`, `suD0_k1ng`, technique T1078, and the pre-attack `frag-id` 1/3 and 2/3 entries.

## Notes

The platform accepts `BluRange{...}`, `BlueRange{...}` or the bare value. The two `.tar.xor` files decrypt to text, not tar archives. `persistence.tar.xor` / `privesc.tar.xor` come from the author bundle (not supplied live).

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `CHALLENGE_BRIEF.txt` | 8181 | `0cfbd35ef34e11ac36eef1716ef390c88bb63654ac881cb37e626582cbbbdab2` |
| `auth_spray.log` | 15348 | `0517290d488f03e45add568846a1075e051cf1b3abae774d169b47a292442c97` |
| `lateral_move.json.xor` | 7806 | `51eb438c06c17533ae79dc0d769429ad5be317d3ddf6170d205b244de9bc9670` |
| `persistence.tar.xor` | 5173 | `c8e7c7f6f55fe91ef2cb57f68971d9d62a76fe2484e2ad20b30904570f0dbadd` |
| `privesc.tar.xor` | 9445 | `60cd2ca6c339fe801b26fbc22514e05aa30326f0705f9be577e7e1d848bde770` |
