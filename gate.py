import requests
import sys

if len(sys.argv) < 2:
    print("Usage: python gate.py PACKAGE-NAME")
    exit()

name = sys.argv[1].lower()

top_url = "https://hugovk.github.io/top-pypi-packages/top-pypi-packages-30-days.min.json"
try:
    top_data = requests.get(top_url, timeout=10).json()
except requests.exceptions.RequestEXception:
    print("Couldn't load the top PyPi list.")
    exit()

top_names = []
for row in top_data["rows"]:
    top_names.append(row["project"])

print("Top packages loaded:", len(top_names))

if name in top_names:
    print(name, "is unknown top package. Looks legit.")
else:
    print(name, "is NOT in the top list. Check the spelling.")
    
