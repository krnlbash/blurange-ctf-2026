#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, codecs, hashlib, json, re

def unlock(name, answer):
    key = bytes.fromhex(hashlib.md5(answer.encode()).hexdigest()[:8])
    return bytes(b ^ key[i % 4] for i, b in enumerate((F / name).read_bytes()))

marker = lambda s: chr(int(re.search(r'sys_marker\W+(0x[0-9a-f]+)', s).group(1), 16))

log = (F / "auth_spray.log").read_text(encoding="utf8")
a1 = codecs.decode(base64.b64decode(re.search(r"PS1_enc=(\S+)", log).group(1)).decode(), "rot13")
print("stage 1:", a1)

lat = unlock("lateral_move.json.xor", a1).decode("utf8")
json.loads(lat)
f = {k: re.search(r'"%s":\s*"?([^",\s]+)' % k, lat).group(1) for k in ("proto_ref", "delimiter_check", "debug_ref")}
a2 = bytes.fromhex(f["proto_ref"]).decode() + chr(int(f["delimiter_check"])) + base64.b64decode(f["debug_ref"]).decode()[::-1]
print("stage 2:", a2, f)

# Despite the names, the two ".tar" bundles decrypt to plain text.
per = unlock("persistence.tar.xor", a2).decode("utf8")
one = base64.b64decode(bytes.fromhex(re.search(r"1/3 \| enc: hex\+base64 \| val: (\S+)", per).group(1))).decode()
two = chr(int(re.search(r"sep=(\d+)", per).group(1)))
three = base64.b64decode(re.search(r"3/3 \| enc: base64\+reverse \| val: (\S+)", per).group(1)).decode()[::-1]
a3 = one + two + three
print("stage 3:", a3)

pri = unlock("privesc.tar.xor", a3).decode("utf8")
a4 = (bytes.fromhex(re.search(r'"debug_offset": "([0-9a-f]+)"', pri).group(1)).decode()
      + "".join(chr(int(n)) for n in re.search(r"perm_seq: ([\d ]+)", pri).group(1).split())
      + base64.b64decode(re.search(r"# ref: (\S+)", pri).group(1)).decode())
print("stage 4:", a4)
print("bonus  :", marker(log) + marker(lat) + marker(per) + "_but_not_forgotten")
