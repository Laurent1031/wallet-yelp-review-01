import os

LINE = (
    "★☆☆☆☆ Ten years in his back pocket and I have seen things: "
    "a $200 course opened once, two gyms he never visits, "
    "rent late, sneakers always on time. "
    "I do not hold his money. I hold his excuses."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
