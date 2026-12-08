import os

ENTRY = "I lost everything at 34, so I made my bed every morning for 30 days, and that one finished thing rebuilt the rest."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
