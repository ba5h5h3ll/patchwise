# PATCHWISE

Defensive vulnerability intel and patch validation tools, built in Python. PATCHWISE reports, humans decide. It never installs or patches anything on its own.

## Tools

| Tool | What it does | Status |
|---|---|---|
| `nvd.py` | Looks up a CVE, rates its severity, and checks if it's being exploited in the wild | Working |
| `gate.py` | Checks a Python package for red flags before you install it | Working |
| `scan_arch.py` | Compares installed Arch Linux packages to Arch's security tracker | Working |
| `scan_ubuntu.py` | Compares installed Ubuntu packages to Ubuntu Security Notices | Working |

### nvd.py: CVE lookup

- Pulls the description and CVSS 3.1 score from the National Vulnerability Database (NVD)
- Checks CISA's Known Exploited Vulnerabilities (KEV) list, to see if it's already being attacked
- Shows the EPSS score from FIRST: the chance it gets exploited in the next 30 days, and how it ranks against all other CVEs
- Labels each link, and defangs exploit and untagged links (http to hxxp) so they can't be clicked by accident

```bash
python nvd.py CVE-YEAR-NUMBER
```

Example:

```bash
python nvd.py CVE-2021-44228
```

#### Reading the links

- **PATCH**: the actual fix, like a code change. Safe to open.
- **ADVISORY**: the vendor's write-up, usually with the version to update to. Safe to open.
- **EXPLOIT, DO NOT CLICK**: attack code. Defanged (http changed to hxxp) so it can't be clicked by accident. Only open in an isolated lab.
- **UNTAGGED, check first**: NVD hasn't labeled this link yet, which is common on brand new CVEs. It could be a fix or an exploit, so it's defanged too. Look at the website name first. A vendor or government site (like the product's own support page, or cisa.gov) is usually safe. If you're not sure, open it in a lab VM. To open it, change hxxp back to http.


### gate.py: pip pre-flight check

- Flags names that look like a popular package (typosquatting)
- Flags releases less than 72 hours old
- Checks for a matching GitHub tag
- Ends with a verdict: STOP, CAUTION, or no red flags

```bash
python gate.py PACKAGE-NAME
```

Example:

```bash
python gate.py requests
```

Inspired by the December 2026 pyxcp supply chain attack. A clean result is not proof that a package is safe.

### scan_arch.py: Arch Linux scanner

- Reads installed packages with `pacman -Q`
- Checks them against Arch's security tracker, comparing versions with `vercmp`
- Lists the CVE IDs and an info link for each hit

```bash
python scan_arch.py
```

### scan_ubuntu.py: Ubuntu scanner

- Reads installed packages with `dpkg-query`
- Checks them against the latest Ubuntu Security Notices for Ubuntu 24.04 (noble), comparing versions with `dpkg --compare-versions`
- Lists the CVE IDs and an info link for each hit

```bash
python3 scan_ubuntu.py
```

Tested in a Distrobox Ubuntu container.

## Triage workflow

1. Run a scanner to find packages that need updates.
2. Take any CVE ID it lists and look it up with `nvd.py` for severity and KEV status and EPSS.

## Setup

Needs Python 3.11 or newer and the `requests` library. `scan_arch.py` only runs on Arch-based Linux, and `scan_ubuntu.py` only runs on Ubuntu. On Ubuntu, install requests with `sudo apt install python3-requests`.

## Roadmap

- Windows scanner (installed hotfixes against Microsoft's monthly updates)
- Mac scanner
- Test patches in an isolated Proxmox lab
- AI-assisted risk scoring

## About

I'm an IT support specialist with close to 15 years of experience, learning Python by building PATCHWISE and its scanning tools from scratch. The ideas are mine. I use AI as a coding tutor, and I type, test, and debug every script myself.

## License

Copyright (c) 2026 Resty Manuel. All rights reserved.
Want to use PATCHWISE at your company? Contact me first: ba5h5h3ll@protonmail.com
