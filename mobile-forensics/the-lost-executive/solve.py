#!/usr/bin/env python3
from pathlib import Path
F = Path(__file__).parent / "files"

import json

last = json.loads((F / "google_maps_timeline.json").read_text())["timelineData"][-1]
print(last["timestamp"], last["address"])
print("BluRange{%s,%s,%s}" % (last["latitude"], last["longitude"], last["location_name"]))
name = last["location_name"].replace(" ", "_")
print("BluRange{%s,%s,%s}  <- platform accepted this underscore form" % (last["latitude"], last["longitude"], name))
