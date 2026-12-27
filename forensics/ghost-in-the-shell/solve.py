#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, re

key = int(re.search(r"-s (0x[0-9a-fA-F]+)", (F / "volatility_cmdliine.txt").read_text()).group(1), 16)
blob = re.search(r"xxx\s*:\s*(\S+)", (F / "registry_run_keys.txt").read_text()).group(1)
print("BlueKey:", blob, " XOR key:", hex(key))
print(bytes(b ^ key for b in base64.b64decode(blob)).decode())
