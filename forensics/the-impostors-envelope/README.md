# The Impostor's Envelope

forensics, 191 pts, by Muhammad Bin Yousaf.
flag: `BluRange{sp00f_d3t3ct3d_4l1gnm3nt_f41l}`

## the gist

spoofed CEO email asking for a wire. find how it got past DMARC, flag is in the attachment.

## how i did it

1. email shows dkim fail, spf pass, dmarc fail, sent from 198.51.100.42.
2. that same ip is row 4 in the dmarc xml, disposition none. spf passed on a subdomain under relaxed alignment, so it slipped through.
3. in attachment.txt the sPayload line is a bunch of Chr() calls plus a literal string. joined them.
4. base64 decoded twice and got the flag.

theres a script: `python solve.py` (python 3, no installs).

## watch out for

the Vendor Authorization Portal link in the body goes nowhere. decoy.

## files

`attachment.txt`, `dmarc_report.xml`, `email.eml`
