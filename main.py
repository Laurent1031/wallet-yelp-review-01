import os

LINE = (
    "★★☆☆☆ Eight years I have held his cards and his secrets: "
    "a $47 air fryer at 2 a.m., a gym app unopened since March, "
    "Duolingo Plus to order tacos. "
    "I am not his wallet anymore. I am his accomplice."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
