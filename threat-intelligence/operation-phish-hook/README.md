# Operation Phish-Hook

> phishing email, find the true sender, the technique and the malware family. format BluRange{ip_attckid_family}.

`threat-intelligence`  ·  `415 pts`  ·  `partial`

the malware family i couldnt verify offline.

## how i did it

1. X-Originating-IP is 103.22.45.18 (the From and a private Received ip are decoys).
2. the base64 blob decodes to a download command with a sha256 in it.
3. phishing maps to ATT&CK T1566.
4. look the hash up on virustotal for the family.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{103.22.45.18_T1566_agenttesla}`

</details>

## notes

got the ip and hash fine. agenttesla is the expected answer, i couldnt check it without virustotal access.

## files

`intercepted_email.txt`
