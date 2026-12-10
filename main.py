import time
import os

with open("README.md", "r", encoding="utf-8") as f:
    print(f.read())

time.sleep(2)
os.system("cls" if os.name == "nt" else "clear")