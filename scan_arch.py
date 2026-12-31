import subprocess
import requests

def older(installed, fixed):
    out = subprocess.run(["vercmp", installed, fixed], capture_output=True, text=True)
    return int(out.stdout) < 0
    
result = subprocess.run(["pacman", "-Q"], capture_output=True, text=True)

packages = {}
for line in result.stdout.splitlines():
    name, version = line.split()
    packages[name] = version

print("Packages installed:", len(packages))
print("Python version:", packages["python"])

arch_url = "https://security.archlinux.org/issues/all.json"
try:
    arch_list = requests.get(arch_url, timeout=10).json()
except requests.exceptions.RequestException:
    print("Couldn't load Arch's security list.")
    exit()

for avg in arch_list:
    if avg["status"] == "Not affected":
        continue
    for pkg in avg["packages"]:
        if pkg in packages:
            mine = packages[pkg]
            fixed = avg["fixed"]
            if fixed is None or older(mine, fixed):
                print(avg["name"], pkg, mine, "fixed in:", fixed)
                print("    CVEs:", ", ".join(avg["issues"]))
                print("    Info:", "https://security.archlinux.org/" + avg["name"])
