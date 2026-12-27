# The Malicious Attachment

| | |
|---|---|
| Category | forensics |
| Points | 202 |
| Author | Umer |
| Status | PARTIAL |
| Flag | not recorded |

## Challenge

An employee received a vendor invoice whose attachment asked for credentials. Identify the infrastructure collecting them.

## Solution

1. The export reports the attachment is HTML disguised as a PDF.
2. It reports the form posts to `invoice-secure-portal.xyz`.

## Traps

`bulk-mailer-service.ru` is the sending infrastructure, not the collection host.

## Notes

`malicious_attachment.eml` was never supplied, so nothing could be checked and no file is in this folder. The accepted flag was not recorded.

## Files

The challenge file was not supplied.
