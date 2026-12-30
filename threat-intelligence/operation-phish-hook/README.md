# Operation Phish-Hook

threat-intelligence, 415 pts, by U5M4N (M. Usman).
flag: `BluRange{103.22.45.18_T1566_agenttesla}`
the malware family i couldn't verify offline.

## the gist

phishing email, find the true sender, the technique and the malware family. format BluRange{ip_attckid_family}.

## how i did it

1. X-Originating-IP is 103.22.45.18 (the From and a private Received ip are decoys).
2. the base64 blob decodes to a download command with a sha256 in it.
3. phishing maps to ATT&CK T1566.
4. look the hash up on virustotal for the family.

theres a script: `python solve.py` (python 3, no installs).

## notes

got the ip and hash fine. agenttesla is the author's answer, i couldn't check it without virustotal access.

## files

`intercepted_email.txt`
