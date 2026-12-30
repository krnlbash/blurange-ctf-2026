# The Malicious Attachment

forensics, 202 pts, by Umer.
flag: didn't get it.
i never got the file, so this is from the export only.

## the gist

invoice email whose attachment asks for creds. find where the creds get sent.

## how i did it

1. attachment is html pretending to be a pdf.
2. its form posts to invoice-secure-portal.xyz, that's the answer.

## watch out for

the Received headers point at bulk-mailer-service.ru, that's the sender infra not the collection host.

## notes

malicious_attachment.eml was never uploaded so i couldn't check any of this. no flag recorded.
