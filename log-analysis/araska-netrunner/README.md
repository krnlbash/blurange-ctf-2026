# Araska Netrunner

log-analysis, 321 pts, by tomcatfisher / fishertomcat (Syed Nayalish bundle).
flag: `BluRange{r00t_0f_all_3vil}`

## the gist

4 stage chain. each answer is the xor key for the next locked file. flag is stage 4. read files/CHALLENGE_BRIEF.txt.

## how i did it

1. key for each file = first 8 hex chars of md5(previous answer), repeating xor.
2. stage 1 auth_spray.log: PS1_enc, base64 then rot13, gives ph4ntom_j4ck.
3. stage 2 lateral_move.json: proto_ref (hex), delimiter_check (ascii), debug_ref (base64 reversed), gives T1021.004.
4. stage 3 persistence: the three attack-window frag-id values, gives cr0n_gh0st.
5. stage 4 privesc: debug_offset (hex), perm_seq (ascii), sudoers ref (base64), gives r00t_0f_all_3vil.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

session token s1lv3rh4nd_r0se, judy_A_ins1der, suD0_k1ng, technique T1078, and the pre-attack frag-id entries. all noise.

## notes

platform takes BluRange{...}, BlueRange{...} or just the bare value. bonus flag is the three sys_marker bytes spelling 404. the two .tar.xor files decrypt to plain text, not actual tars.

## files

`CHALLENGE_BRIEF.txt`, `auth_spray.log`, `lateral_move.json.xor`, `persistence.tar.xor`, `privesc.tar.xor`
