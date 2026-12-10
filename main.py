import os

TEXT = "Sorry I'm late, my cat claimed my shoes as a bed and I was legally required to wait out her nap."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
