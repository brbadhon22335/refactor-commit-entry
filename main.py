import os

LINE = (
    "refactor: folded 40,000 lines into one elegant doEverything(), "
    "taught it your passwords, and left production a sticky note "
    "saying 'you're welcome'."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
