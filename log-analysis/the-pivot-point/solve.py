#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import base64, json

for line in (F / "CTF File - New_system_events.txt").read_text().splitlines():
    e = json.loads(line)
    if e["IpAddress"] == "10.10.5.87":
        print(e["TimeCreated"], e["EventID"], e["SubjectUserName"], e.get("NewAccountName", ""), e.get("TaskName", ""))
        if e["EventID"] == 4698:
            print(base64.b64decode(e["TaskName"].split("_", 1)[1]).decode())
