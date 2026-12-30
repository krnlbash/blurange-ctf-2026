# The Malicious Attachment

> invoice email whose attachment asks for creds. find where the creds get sent.

`forensics`  ·  `202 pts`  ·  `open`

never got the file for this one.

## how i did it

1. the attachment is html pretending to be a pdf.
2. its form posts to invoice-secure-portal.xyz, thats the answer.

no flag on this one yet.

## watch out for

the Received headers point at a .ru mailer, thats the sender infra not the collection host.

## notes

the .eml was never uploaded so i couldnt actually test any of this. no flag.
