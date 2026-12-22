import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("This is your final warning: after me, you'll have to talk to the people at this table.")
