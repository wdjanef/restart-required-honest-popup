import os

os.makedirs("/output", exist_ok=True)
entry = "Restart required to install updates. Your open apps will close; save your work first. It usually takes a few minutes, and you can postpone until tonight."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
