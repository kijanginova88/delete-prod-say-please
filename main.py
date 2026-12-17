import os

LINE = (
    "With deepest apologies, I've deleted the production database — "
    "entirely my fault, no excuses; please let me have the honour of "
    "rebuilding it beside you all night, snacks included."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
