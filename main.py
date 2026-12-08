line = "★★★☆☆ — Rotates me weekly for the 'aesthetic,' reads my crispy brown tips as new growth, and calls me dramatic whenever I drop a leaf in protest."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
# End of entry — houseplant review line in /output/entry.txt, 199 chars or fewer
