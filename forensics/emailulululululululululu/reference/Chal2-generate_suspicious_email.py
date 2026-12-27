#!/usr/bin/env python3

import base64, hashlib, os, struct, zlib, sys, io
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

# ─── Challenge constants ───────────────────────────────────────────────────────
FLAG       = "BlueRange{4dv4nc3d_3m41l_f0r3ns1cs}"
MESSAGE_ID = "20250428041430.1B9C3A7E44@micros0ft-support.com"

# Derive AES key = MD5 of Message-ID (as hex string, 32 bytes = 256 bits)
aes_key_hex = hashlib.md5(MESSAGE_ID.encode()).hexdigest()   # 32 hex chars = 16 bytes
aes_key     = aes_key_hex.encode()[:32]                      # take 32 bytes for AES-256

# Fixed IV (16 bytes) — will be base64'd and placed in X-Mail-Routing header
IV_BYTES    = bytes.fromhex("4d61696c526f757465496e666f303031")   # "MailRouteInfo001"
IV_B64      = base64.b64encode(IV_BYTES).decode()

def aes_encrypt(plaintext: str, key: bytes, iv: bytes) -> str:
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ct     = cipher.encrypt(pad(plaintext.encode(), AES.block_size))
    return base64.b64encode(ct).decode()

ENCRYPTED_FLAG = aes_encrypt(FLAG, aes_key, IV_BYTES)

print(f"[*] AES Key (MD5 of Message-ID): {aes_key.decode()}")
print(f"[*] IV (base64)                : {IV_B64}")
print(f"[*] Encrypted flag (base64)    : {ENCRYPTED_FLAG}")

# ─── Build minimal but valid PDF with flag in Creator metadata ────────────────

def build_pdf(creator_field: str) -> bytes:
    """Construct a minimal valid PDF with the encrypted flag in /Creator."""
    pdf = f"""%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj

2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj

3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792]
   /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>
endobj

4 0 obj
<< /Length 44 >>
stream
BT /F1 12 Tf 100 700 Td (Invoice #2025-04) Tj ET
endstream
endobj

5 0 obj
<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>
endobj

6 0 obj
<< /Type /Info
   /Title (Invoice April 2025)
   /Author (Accounts Department)
   /Subject (Payment Invoice)
   /Creator ({creator_field})
   /Producer (Microsoft Word 2019)
   /CreationDate (D:20250401120000+05'00')
>>
endobj

xref
0 7
0000000000 65535 f
0000000009 00000 n
0000000058 00000 n
0000000115 00000 n
0000000266 00000 n
0000000360 00000 n
0000000441 00000 n

trailer
<< /Size 7 /Root 1 0 R /Info 6 0 R >>
startxref
600
%%EOF"""
    return pdf.encode()

pdf_bytes  = build_pdf(ENCRYPTED_FLAG)
pdf_b64    = base64.b64encode(pdf_bytes).decode()

# Split b64 into 76-char lines for MIME
def wrap76(s):
    return "\r\n".join(s[i:i+76] for i in range(0, len(s), 76))

pdf_b64_wrapped = wrap76(pdf_b64)

# ─── Plain-text body (base64-encoded) ─────────────────────────────────────────
BODY_TEXT = (
    "Dear Valued Client,\r\n\r\n"
    "Please find attached your invoice for April 2025.\r\n\r\n"
    "This invoice is due within 30 days of receipt.\r\n"
    "If you have any questions, please contact accounts@legit-company.com\r\n\r\n"
    "Regards,\r\nAccounts Department\r\nLegit Company Ltd.\r\n"
)
body_b64 = base64.b64encode(BODY_TEXT.encode()).decode()
body_b64_wrapped = wrap76(body_b64)

# ─── Assemble the EML ─────────────────────────────────────────────────────────
BOUNDARY = "=_MimePart_Invoice_20250428_0xD34DB33F"

eml = f"""Return-Path: <accounts@legit-company.com>
Received: from mail-out.legit-company.com (mail-out.legit-company.com [198.51.100.22])
        by mx.victim-corp.net (Postfix) with ESMTPS id 9F3A1CC042
        for <finance@victim-corp.net>; Mon, 28 Apr 2025 17:45:12 +0500 (PKT)
Received: from relay4.eu-west.legit-company.com (relay4.eu-west.legit-company.com [203.0.113.88])
        by mail-out.legit-company.com (Postfix) with ESMTP id 7A2C0BB031
        for <finance@victim-corp.net>; Mon, 28 Apr 2025 12:45:09 +0000 (UTC)
Received: from smtp-gateway.tor-exit-node.net (unknown [185.220.101.47])
        by relay4.eu-west.legit-company.com (Postfix) with ESMTPA id 5B1D9AA020
        for <finance@victim-corp.net>; Mon, 28 Apr 2025 14:45:05 +0200 (CEST)
Received: from [10.88.44.201] (attacker-internal [10.88.44.201])
        by smtp-gateway.tor-exit-node.net (Exim 4.94) with ESMTPA id 3C0E8991F
        for <finance@victim-corp.net>; Mon, 28 Apr 2025 03:45:01 -0800 (PST)
Message-ID: <{MESSAGE_ID}>
Date: Mon, 28 Apr 2025 09:45:00 +0500 (PKT)
From: "Accounts Department" <accounts@legit-company.com>
Reply-To: attacker-harvest@protonmail.com
To: finance@victim-corp.net
Subject: Invoice April 2025 - Action Required
MIME-Version: 1.0
Content-Type: multipart/mixed; boundary="{BOUNDARY}"
X-Mailer: Microsoft Outlook 16.0.14326.20454
X-Mail-Routing: route=EU-WEST; iv={IV_B64}; hop=4; ts=1714268700
X-Spam-Status: No, score=-1.2
Authentication-Results: mx.victim-corp.net;
   spf=softfail (sender IP 185.220.101.47 not in SPF record) smtp.mailfrom=legit-company.com;
   dkim=fail (signature verification failed) header.d=legit-company.com;
   dmarc=fail action=quarantine header.from=legit-company.com

--{BOUNDARY}
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: base64

{body_b64_wrapped}

--{BOUNDARY}
Content-Type: application/pdf; name="invoice_april2025.pdf"
Content-Transfer-Encoding: base64
Content-Disposition: attachment; filename="invoice_april2025.pdf"

{pdf_b64_wrapped}

--{BOUNDARY}--
"""

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "suspicious_email.eml")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(eml)

print(f"[+] Written: {out_path}")
print()
print("=== SOLVE SUMMARY ===")
print(f"  Message-ID    : {MESSAGE_ID}")
print(f"  AES Key (hex) : {aes_key.decode()}  (MD5 of Message-ID)")
print(f"  IV (b64)      : {IV_B64}  (from X-Mail-Routing header)")
print(f"  Encrypted flag: {ENCRYPTED_FLAG}  (in PDF /Creator field)")
print(f"  True origin IP: 185.220.101.47  (hop 3 — timezone jump +08:00 anomaly)")
print(f"  Flag          : {FLAG}")
