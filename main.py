import os

os.makedirs("/output", exist_ok=True)
entry = "Restart required. Mid-sentence, unsaved, one good thought from done — I picked the worst second on purpose. Save first; tonight is fine."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
