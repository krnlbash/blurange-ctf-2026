# The Lost Executive

| | |
|---|---|
| Category | mobile-forensics |
| Points | 299 |
| Author | Saniya Arshad |
| Status | REPRODUCED + platform-accepted |
| Flag | `BluRange{37.7749,-122.4194,Microsoft_Reactor_San_Francisco}` |

## Challenge

Find the last known location of a missing executive from a phone extraction. Format: `BluRange{latitude,longitude,location_name}`.

## Solution

1. The last entry in `google_maps_timeline.json` gives the coordinates and place.
2. GPS, Wi-Fi, message and calendar records agree.
3. The platform wants spaces in the place name replaced by underscores.

Run `python solve.py` (Python 3, no packages).

## Notes

The spaced form `...,Microsoft Reactor San Francisco}` was REJECTED; the underscore form was accepted. Two platform files have "important" markers stripped; originals in `reference/author-bundle`.

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `apps_activity.log` | 3884 | `e67183a02e0baab4c56fce1fab5c3361d414b8419438b2c6704206462b1e0c73` |
| `calendar_events.txt` | 2722 | `50e1400b697faadd05063287ce7120643bde297d4dbb48ad7aad893227c974a3` |
| `device_info.txt` | 3923 | `a711536edd650ad68af1b10e7d3f9fa1ceb6407ddbdd11842ef45fbb96fc9d61` |
| `device_messages.txt` | 2658 | `db68566c187be0654f16a20056f0711dec827e6c7f06edde1d496addbd590321` |
| `file_structure.txt` | 367 | `3eafa934a4a493d767f210bf4f5042847bb3dece24b0812f2d4326d010ab8e70` |
| `google_maps_timeline.json` | 1669 | `39fe05a559e33ea540a26bbe883a51afdcb10eee717f8fce097b440ad362646d` |
| `gps_coordinates.txt` | 1959 | `daec4337264c9b0d926f147142fd8b5a4775b82cdbed2bd3dbaa0099bf448383` |
| `wifi_logs.txt` | 2546 | `fe4c0fc945885c34631c9015daec561f43a56a50383467ba39e466b03d0f1f1b` |
