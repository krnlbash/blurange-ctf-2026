# The Lost Executive

> phone dump, find the guys last known location. format is BluRange{lat,long,place}.

`mobile-forensics`  ·  `299 pts`  ·  `solved`

## how i did it

1. last entry in google_maps_timeline.json has the coords and the place name.
2. gps, wifi, messages and calendar all agree.
3. the place name needs underscores instead of spaces.

run it: `python solve.py` (python 3, nothing to install).

<details>
<summary>flag</summary>

`BluRange{37.7749,-122.4194,Microsoft_Reactor_San_Francisco}`

</details>

## notes

the spaced version got rejected, the underscore version got accepted. two of the files have the *** markers stripped out.

## files

`apps_activity.log`, `calendar_events.txt`, `device_info.txt`, `device_messages.txt`, `file_structure.txt`, `google_maps_timeline.json`, `gps_coordinates.txt`, `wifi_logs.txt`
