import os

LINE = (
    "★☆☆☆☆ Ten years in his back pocket and I have seen things: "
    "a $200 course opened once, two gyms he never visits, "
    "rent late, sneakers always on time. "
    "I do not hold his money. I hold his excuses."
)

OUT_DIR = "/output"
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as out:
    out.write(LINE)
