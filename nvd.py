import re
import requests
import sys

def rate(score):
    if score >= 9:
        return "CRITICAL"
    elif score >= 7:
        return "HIGH"
    elif score >= 4:
        return "MEDIUM"
    elif score > 0:
        return  "LOW"
    return "NONE"

def clean(text):
    safe = ""
    for ch in text:
        if ch.isprintable() or ch == "\n":
            safe += ch
    return safe

if len(sys.argv) < 2:
    print("Usage: python nvd.py CVE-ID")
    exit()

cve_id = sys.argv[1].upper()

if not re.fullmatch(r"CVE-\d{4}-\d{4,}", cve_id):
    print(f"{cve_id} doesn't look like a CVE ID. Example: CVE-2021-44228")
    exit()

url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?cveId={cve_id}"

try:
    response = requests.get(url, timeout=10)
except requests.exceptions.RequestException:
    print("Couldn't reach NVD. Check your connection.")
    exit()

if response.status_code != 200:
    print(f"Couldn't find {cve_id}. Status: {response.status_code}")
    exit()

data = response.json()
print(data["totalResults"])

if data["totalResults"] == 0:
    print(f"No NVD record for {cve_id}.")
    exit()

cve = data["vulnerabilities"][0]["cve"]
print(cve["id"])

description = cve["descriptions"][0]["value"]
print(clean(description))

metrics = cve["metrics"]
if "cvssMetricV31" in metrics:
    score = metrics["cvssMetricV31"][0]["cvssData"]["baseScore"]
    print(score)
    print(rate(score))
else:
    print("No CVSS 3.1 score for this one.")

kev_url = "https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json"

try:
    kev_response = requests.get(kev_url, timeout=10)
    kev_list = kev_response.json()["vulnerabilities"]
except requests.exceptions.RequestException:
    kev_list = None

if kev_list is None:
    print("KEV: UNKNOWN, couldn't load CISA's list")
else:
    match = None
    for items in kev_list:
        if items["cveID"] == cve_id:
            match = items

    if match:
        print("KEV: YES, exploited in the wild")
        print("Added to KEV:", match["dateAdded"])
        print("Fix due by:", match["dueDate"])
        print("CISA says:", clean(match["requiredAction"]))
    else:
        print("KEV: No, not on CISA's list")            

epss_url = f"https://api.first.org/data/v1/epss?cve={cve_id}"

try:
    epss_data = requests.get(epss_url, timeout=10).json()["data"]
except requests.exceptions.RequestException:
    epss_data = None

if epss_data is None:
    print("EPSS: UNKNOWN, couldn't reach FIRST")
elif not epss_data:
    print("EPSS: no score yet")
else:
    chance = float(epss_data[0]["epss"]) * 100
    rank = float(epss_data[0]["percentile"]) * 100
    print(f"EPSS: {chance:.1f}% chance of exploit in the next 30 days")
    print(f"Risker than {rank:.0f}% of all CVEs")

print("Links:")
for ref in cve["references"]:
    tags = ref.get("tags", [])
    link = clean(ref["url"])
    if "Exploit" in tags:
        # Defranged: https changes to the hxxp so it can't be clicked.
        # To use in the lab only, change hxxp back to https by hand.
        print("EXPLOIT, DO NOT CLICK:", link.replace("http", "hxxp"))
    elif "Patch" in tags:
        print("PATCH:", link)
    elif "Vendor Advisory" in tags:
        print("ADVISORY:", link)
    else:
        # Untagged: NVD hasn't labeled this yet, commonn on brand new CVEs.
        # Could be a patch or an exploit, so it's defanged. Check it in the lab first.
        print("UNTAGGED, check first:", link.replace("http", "hxxp"))
