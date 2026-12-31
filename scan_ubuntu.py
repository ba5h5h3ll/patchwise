import subprocess
import requests

result = subprocess.run(
    ["dpkg-query", "-W", "-f=${Package} ${Version}\n"],
    capture_output=True, text=True
)

packages = {}
for line in result.stdout.splitlines():
    name, version = line.split(" ", 1)
    packages[name] = version

print("Installed packages:", len(packages))

usn_url = "https://ubuntu.com/security/notices.json?release=noble&limit=20"
try:
    usn_data = requests.get(usn_url, timeout=15).json()
except requests.exceptions.RequestException:
    print("Couldn't reach Ubuntu's securirty feed.")
    exit()

notices = usn_data["notices"]
print("Notices loaded:", len(notices))

def older(mine, fixed):
    check = subprocess.run(["dpkg", "--compare-versions", mine, "lt", fixed])
    return check.returncode == 0

hits = 0
for usn in notices:
    for pkg in usn.get("release_packages", {}).get("noble", []):
        if pkg.get("is_source"):
            continue
        name = pkg["name"]
        if name in packages and older(packages[name], pkg["version"]):
            hits += 1
            print(usn["id"], name, packages[name], "fixed in:", pkg["version"])
            print("    CVEs:", ", ".join(usn.get("cves_ids", [])))
            print("    Info:", "https://ubuntu.com/security/notices/" + usn["id"])
            
print("Packages needing updates:", hits)        
