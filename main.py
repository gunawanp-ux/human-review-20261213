import os

ENTRY = "Great graphics, terrible battery, sleep sold as a subscription, and the tutorial never actually ends. 2/5 stars"

print(ENTRY)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
