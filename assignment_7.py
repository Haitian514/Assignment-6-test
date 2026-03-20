"""
COMP 163 - Introduction to Programming
Assignment: Chapter 7 - Course Schedule Formatter
Name: [Sean Telemaque]
GitHub Username: [Haitian514]
Date: [2/28/2026]
Description: [Program reads course registration data, standardizes formatting, detects scheduling conflicts, and produces a formatted report.]
AI Usage: [Used ChatGPT to assist with code strucuring. As well as Debugging and helping write better Git commit messages.]
"""

# ============================================================
# Step 1: Input Parsing & Course Code Formatting
# ============================================================
courses = []  # list of dictionaries

# Day maps (used later too)
day_full = {"M": "Monday", "T": "Tuesday", "W": "Wednesday", "R": "Thursday", "F": "Friday"}
day_short = {"M": "Mon", "T": "Tue", "W": "Wed", "R": "Thu", "F": "Fri"}
day_order = ["M", "T", "W", "R", "F"]

while True:
    line = input().strip()
    if line.upper() == "DONE":
        break
    if line == "":
        continue

    parts = line.split("|")
    while len(parts) < 5:
        parts.append("")
    raw_code, raw_title, raw_days, raw_time, raw_room = parts[:5]

    # -------- Code formatting: make "CS 163" --------
    s = raw_code.strip().upper()

    # Keep only letters/digits/spaces
    cleaned = ""
    for ch in s:
        if ch.isalpha() or ch.isdigit() or ch.isspace():
            cleaned += ch

    letters = ""
    digits = ""
    for ch in cleaned:
        if ch.isalpha():
            letters += ch
        elif ch.isdigit():
            digits += ch

    digits = digits.lstrip("0") or "0"
    code = (letters + " " + digits).strip()

# ============================================================
# Step 2: Title and Room Formatting
# ============================================================
# Title: collapse spaces + title case each word
    title_words = raw_title.strip().split()
    title = ""
    for w in title_words:
        title += w.capitalize() + " "
    title = title.strip()

    # Room: same idea
    room_words = raw_room.strip().split()
    room = ""
    for w in room_words:
        room += w.capitalize() + " "
    room = room.strip()

# ============================================================
# Step 3: Day Code Expansion
# ============================================================
   # Read one character at a time (ignore separators)
days_input = raw_days.strip().upper()
day_codes = []
for ch in days_input:
        if ch in day_full and ch not in day_codes:
            day_codes.append(ch)

    # Put in standard order M T W R F
ordered_codes = []
for d in day_order:
    if d in day_codes:
            ordered_codes.append(d)
    day_codes = ordered_codes

    # Full names for COURSE blocks
    days_full_list = []
    for d in day_codes:
        days_full_list.append(day_full[d])
    days_full = "/".join(days_full_list)

    # Short names for printing
    days_short_list = []
    for d in day_codes:
        days_short_list.append(day_short[d])
    days_short_str = "/".join(days_short_list)

# ============================================================
# Step 4: Time Standardization
# ============================================================
t = raw_time.strip().upper().replace(".", "")
    # remove spaces
t_compact = ""
for ch in t:
    if ch != " ":
            t_compact += ch

    ampm = ""
    if t_compact.endswith("AM"):
        ampm = "AM"
        t_compact = t_compact[:-2]
    elif t_compact.endswith("PM"):
        ampm = "PM"
        t_compact = t_compact[:-2]

    # split hour/minute
    if ":" in t_compact:
        left, right = t_compact.split(":", 1)
    else:
        left = t_compact
        right = "00"

    # keep only digits
    hour_digits = ""
    for ch in left:
        if ch.isdigit():
            hour_digits += ch
    min_digits = ""
    for ch in right:
        if ch.isdigit():
            min_digits += ch

    if hour_digits == "":
        hour_digits = "0"
    if min_digits == "":
        min_digits = "00"

    hour = int(hour_digits)
    minute = int(min_digits)
    if minute < 0:
        minute = 0
    if minute > 59:
        minute = 59

    # decide AM/PM if missing
    if ampm == "":
        if hour >= 13:
            ampm = "PM"
            hour -= 12
        elif hour == 12:
            ampm = "PM"
        else:
            ampm = "AM"
            if hour == 0:
                hour = 12
    else:
        # keep hour in 1..12
        if hour == 0:
            hour = 12
        if hour > 12:
            hour = ((hour - 1) % 12) + 1

    time_std = f"{hour}:{minute:02d} {ampm}"

    # Store course
    courses.append(
        {
            "code": code,
            "title": title,
            "day_codes": day_codes,
            "days_full": days_full,
            "days_short": days_short_str,
            "time": time_std,
            "room": room,
        }
    )
    
# ============================================================
# Step 5: Conflict Detection
# ============================================================
conflicts = []

for i in range(len(courses)):
    for j in range(i + 1, len(courses)):
        c1 = courses[i]
        c2 = courses[j]

        # must have exact same standardized time
        if c1["time"] != c2["time"]:
            continue

        # must share at least one day
        shared = []
        for d in c1["day_codes"]:
            if d in c2["day_codes"]:
                shared.append(d)

        if len(shared) == 0:
            continue

        # build "Monday, Wednesday" in day order
        shared_full = []
        for d in day_order:
            if d in shared:
                shared_full.append(day_full[d])
        day_phrase = ", ".join(shared_full)

        conflicts.append(f"{c1['code']} and {c2['code']} conflict on {day_phrase} at {c1['time']}")

# ============================================================
# Step 6: Full Output & Formatted Printing
# ============================================================
print("=== AGGIE COURSE SCHEDULE ===\n")

for idx in range(len(courses)):
    c = courses[idx]
    print(f"COURSE {idx + 1}:")
    print(f"  Code:  {c['code']}")
    print(f"  Title: {c['title']}")
    print(f"  Days:  {c['days_full']}")
    print(f"  Time:  {c['time']}")
    print(f"  Room:  {c['room']}\n")

print("=== SCHEDULE SUMMARY ===")
print(f"Total courses: {len(courses)}\n")

print("=== CONFLICT REPORT ===")
if len(conflicts) == 0:
    print("No conflicts detected.\n")
else:
    for line in conflicts:
        print(line)
    print()

print("=== FORMATTED FOR PRINTING ===")
for c in courses:
    # widths: code 10, title 26, short days 13, time 11, room none
    print(f"{c['code']:<10}{c['title']:<26}{c['days_short']:<13}{c['time']:<11}{c['room']}")
