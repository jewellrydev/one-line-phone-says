import os

ENTRY = "I'm at 1%, you've ignored me for six hours, and the second you plug me in you demand directions — so I'm routing you to your ex's house and texting her you're outside. Enjoy the closure."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
