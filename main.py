LINE = 'Tell my charger I loved her, delete my screenshots, and never let the group chat know I died at 1%.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
