"""One Percent, One Last Line.

A phone at 1% battery says its final dramatic words.
"""

import os

LINE = "I'm at 1%. Tell my charger I loved her, tell the group chat I saw everything, and tell my owner he still hasn't bought the spare cable."

def write_entry(line):
    """Write the phone's last line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


print(LINE)
write_entry(LINE)
