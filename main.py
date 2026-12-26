"""One Percent, One Last Line — a single funny last line at 1% battery."""

LINE = "Tell my charger I loved her, delete my screenshots, and tell the group chat I died bravely — not at 1%."

assert 1 <= len(LINE) < 140, len(LINE)

print(LINE)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
