import requests

url = "https://services.nvd.nist.gov/rest/json/cves/2.0?cveID=CVE-2021-44228"
response = requests.get(url)

print(response.status_code)


data = response.json()
print(data["totalResults"])


cve = data["vulnerabilities"][0]["cve"]
print(cve["id"])


description = cve["descriptions"][0]["value"]
print(description)

score = cve["metrics"]["cvssMetricV31"][0]["cvssData"]["baseScore"]
print(score)
