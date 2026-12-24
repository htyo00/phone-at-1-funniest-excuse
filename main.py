import os

LINE = "You ignored 20%. Plug me in, or my last 1% sends your 2 a.m. searches to the family group chat."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
