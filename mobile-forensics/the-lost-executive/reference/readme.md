# The Lost Executive - Mobile Forensics Challenge

## Scenario

**Classified Blue Team Investigation**

---

**INCIDENT REPORT:**

VP of Product Strategy David Chen failed to report to his 3:00 PM board meeting. He was last known to be attending a meeting elsewhere. Your team has obtained a forensic dump from his mobile device.

**Your Mission:**
Find David Chen's last known location. Analyze the mobile forensic evidence to determine:
1. **Exact latitude coordinate**
2. **Exact longitude coordinate**
3. **Location name/address**

The answer must be in the format:

BluRange{latitude,longitude,location_name}

Example format (not the real answer):
BluRange{34.0522,-118.2437,Los Angeles Convention Center


---

## Evidence Provided

All evidence is located in the `forensic_dump/` folder:

| File | Description | What to Look For |
|------|-------------|-----------------|
| `google_maps_timeline.json` | Google Maps location history API dump | GPS coordinates and timestamps |
| `gps_coordinates.txt` | Raw GPS data from device sensor | Latitude/longitude values |
| `device_messages.txt` | SMS, Slack, and chat messages | Location mentions and clues |
| `calendar_events.txt` | Device calendar entries | Scheduled meetings and locations |
| `wifi_logs.txt` | WiFi connection history | Network triangulation data |
| `apps_activity.log` | Application activity timeline | When apps were active at locations |
| `device_info.txt` | Device metadata and specs | Device details and timestamps |

---

## Challenge Rules

✓ You may use any file in the forensic dump  
✓ You may use Google Maps to verify coordinates  
✓ You may look at the data in any order  
✓ Cross-reference multiple evidence sources for accuracy  
✗ Do NOT modify any files  
✗ Do NOT use external databases (data is all in the dump)  

---

## Difficulty: MEDIUM-EASY
**Time Limit:** 30-45 minutes  
**Skills Tested:**
- GPS/location data analysis
- Timeline reconstruction
- Evidence correlation
- Mobile forensics fundamentals

---

## How to Submit

1. Analyze all evidence files in `forensic_dump/`
2. Identify the location where David Chen's device was last active
3. Record the exact latitude, longitude, and location name
4. Submit in format: `BluRange{latitude,longitude,location_name}`
5. Give flag to challenge coordinator

---

## Hints (Use if Stuck)

**Hint 1:** Start with `google_maps_timeline.json` - Google data is usually very accurate.

**Hint 2:** Cross-check the GPS coordinates with what you see in `calendar_events.txt` - legitimate locations often have meetings scheduled there.

**Hint 3:** The device was actively connected to a specific WiFi network at the location - check `wifi_logs.txt`.

**Hint 4:** Look at the timestamps - find the LAST activity on the device (highest timestamp).

**Hint 5:** The location name appears in multiple evidence files. If you see the same place mentioned in 3+ files, you've likely found it.

---

**Good luck, investigator! The clock is ticking.** ⏱️

Challenge Version: 1.0

