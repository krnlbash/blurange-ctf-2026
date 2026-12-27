# Operation Phish-Hook

| | |
|---|---|
| Category | threat-intelligence |
| Points | 415 |
| Author | U5M4N (M. Usman) |
| Status | PARTIAL |
| Flag | `BluRange{103.22.45.18_T1566_agenttesla}` |

## Challenge

Find the true sender, the technique and the malware family. Format: `BluRange{TrueSenderIP_Att&ckID_MalwareFamily}`.

## Solution

1. `X-Originating-IP` gives 103.22.45.18 (the `From` and a private `Received` IP are decoys).
2. The Base64 text decodes to a download command with a SHA-256.
3. Phishing is ATT&CK T1566.
4. Look the hash up on VirusTotal for the family.

Run `python solve.py` (Python 3, no packages).

## Notes

IP and hash reproduced. `agenttesla` is the author's answer and could not be checked offline; the T1566 sub-technique is not settled by the description.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `intercepted_email.txt` | 977 | `1c0e71f55221705dcbf2a018aa337f7581b150856bd5501be3febdd766f4a515` |
