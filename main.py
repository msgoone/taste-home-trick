import os

LINE = (
    "Mom's chicken soup: simmer the carcass with one bruised ginger knob, "
    "fish sauce only in the last minute — tastes like being forgiven "
    "before you even confessed."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
