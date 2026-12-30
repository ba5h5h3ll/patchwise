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

if len(sys.argv) < 2:
    print("Usage: python nvd.py CVD-ID")
    exit()

cve_id = sys.argv[1].upper()
url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?cveId={cve_id}"
response = requests.get(url)

if response.status_code != 200:
    print(f"Couldn't find {cve_id}. Status: {response.status_code}")
    exit()

data = response.json()
print(data["totalResults"])

cve = data["vulnerabilities"][0]["cve"]
print(cve["id"])

description = cve["descriptions"][0]["value"]
print(description)

metrics = cve["metrics"]
if "cvssMetricV31" in metrics:
    score = metrics["cvssMetricV31"][0]["cvssData"]["baseScore"]
    print(score)
    print(rate(score))
else:
    print("No CVSS 3.1 score for this one.")

