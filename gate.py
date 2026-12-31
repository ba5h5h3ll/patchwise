import requests
import sys
import difflib
import datetime


if len(sys.argv) < 2:
    print("Usage: python gate.py PACKAGE-NAME")
    exit()

name = sys.argv[1].lower()

top_url = "https://hugovk.github.io/top-pypi-packages/top-pypi-packages-30-days.min.json"
try:
    top_data = requests.get(top_url, timeout=10).json()
except requests.exceptions.RequestException:
    print("Couldn't load the top PyPi list.")
    exit()

top_names = []
for row in top_data["rows"]:
    top_names.append(row["project"])

print("Top packages loaded:", len(top_names))

lookalike = False
if name in top_names:
    print(name, "is a known top package.")
else:
    close = difflib.get_close_matches(name, top_names, n=3, cutoff=0.85)
    if close:
        lookalike - True
        print("WARNING:", name, "looks a lot like:", ", ".join(close))
        print("Possible typosquat. DO NOT install until you check.")
    else:
        print(name, "is not in the top list, and not a lookalike. Still double-check it.")

pypi_url = f"https://pypi.org/pypi/{name}/json"
try:
    pypi_response = requests.get(pypi_url, timeout=10)
except requests.exceptions.RequestException:
    print("Couldn't reach PyPi.")
    exit()

if pypi_response.status_code != 200:
    print(name, "isn't on PyPi at all.")
    exit()

pypi_data = pypi_response.json()
latest = pypi_data["info"]["version"]
files = pypi_data["releases"].get(latest, [])

if not files:
    print("No files found for version", latest)
    exit()

uploaded = datetime.datetime.fromisoformat(files[0]["upload_time_iso_8601"])
now = datetime.datetime.now(datetime.timezone.utc)
hours = (now - uploaded).total_seconds() / 3600

print("Latest version:", latest)
print("Published", round(hours), "hours ago")

if hours < 72:
    print("WARNING: brand new release. Wait a few days, or check it matches a GitHub release.")
else:
    print("Release age looks normal.")                

repo = None
has_tag = None
urls = pypi_data["info"].get("project_urls") or {}
for link in urls.values():
    if "github.com/" in link:
        parts = link.split("github.com/")[1].split("/")
        if len(parts) >= 2:
            repo = parts[0] + "/" + parts[1].replace(".git", "")
            break

if repo is None:
    print("No GitHub repo listed. Can't check tags.")
else:
    tags_url = f"https://api.github.com/repos/{repo}/tags?per_page=100"
    try:
        tag_response = requests.get(tags_url, timeout=10)
    except requests.exceptions.RequestException:
        tag_response = None
    if tag_response is None or tag_response.status_code != 200:
            print("Couldn't load GitHub tags for", repo)
    else:
        tag_names = []
        for tag in tag_response.json():
            tag_names.append(tag["name"])
        if latest in tag_names or "v" + latest in tag_names:
            has_tag = True
            print("GitHub tag found for", latest, "in", repo)
        else:
            has_tag = False
            print("WARNING: no GitHub tag for", latest, "in", repo)            
    
if lookalike or (hours < 72 and has_tag is False):
    print("VERDICT: STOP, Do not install until you check it.")
elif hours < 72 or has_tag is not True:
    print("VERDICT: CAUTION. Look into the warning first.")
else:
    print("VERDICT: No red flag found. Not proof that it's safe.")
