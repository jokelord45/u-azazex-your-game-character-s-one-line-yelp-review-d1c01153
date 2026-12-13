import os

LINE = "★☆☆☆☆ Player looted my corpse, skipped my dying speech, and respawned me into the same lava just to confirm it was, quote, 'still hot.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
