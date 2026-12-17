import os

LINE = (
    "With deepest apologies, I deleted production — entirely my fault, "
    "no excuses; please let me rebuild it beside you all night, coffee "
    "and snacks on me, and I shall guard the backups forever."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
