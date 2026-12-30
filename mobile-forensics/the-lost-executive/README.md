# The Lost Executive

mobile-forensics, 299 pts, by Saniya Arshad.
flag: `BluRange{37.7749,-122.4194,Microsoft_Reactor_San_Francisco}`
accepted.

## the gist

phone dump, find the guy's last known location. format is BluRange{lat,long,place}.

## how i did it

1. last entry in google_maps_timeline.json has the coords and the place name.
2. gps, wifi, messages and calendar all agree.
3. the place name needs underscores instead of spaces.

theres a script: `python solve.py` (python 3, no installs).

## notes

the spaced version got rejected, the underscore version got accepted. two of the live files have the *** markers stripped, originals are in reference/author-bundle.

## files

`apps_activity.log`, `calendar_events.txt`, `device_info.txt`, `device_messages.txt`, `file_structure.txt`, `google_maps_timeline.json`, `gps_coordinates.txt`, `wifi_logs.txt`
