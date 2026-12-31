# PATCHWISE

Defensive vulnerability intel and patch validation tools, built in Python. PATCHWISE reports, humans decide. It never installs or patches anything on its own.

## Tools

| Tool | What it does | Status |
|---|---|---|
| `nvd.py` | Looks up a CVE, rates its severity, and checks if it's being exploited in the wild | Working |
| `gate.py` | Checks a Python package for red flags before you install it | Working |
| `scan.py` | Compares installed Arch Linux packages to Arch's security tracker | In progress |

### nvd.py: CVE lookup

- Pulls the description and CVSS 3.1 score from the National Vulnerability Database (NVD)
- Checks CISA's Known Exploited Vulnerabilities (KEV) list
- Labels fix links, and defangs exploit links (http to hxxp) so they can't be clicked by accident

```bash
python nvd.py CVE-2021-44228
```

### gate.py: pip pre-flight check

- Flags names that look like a popular package (typosquatting)
- Flags releases less than 72 hours old
- Checks for a matching GitHub tag
- Ends with a verdict: STOP, CAUTION, or no red flags

```bash
python gate.py requests
```

Inspired by the December 2026 pyxcp supply chain attack. A clean result is not proof that a package is safe.

## Setup

Needs Python 3.11 or newer and the `requests` library. `scan.py` only runs on Arch-based Linux.

## Roadmap

- Finish the Arch package scanner, then add Ubuntu and Windows
- Test patches in an isolated Proxmox lab
- AI-assisted risk scoring

## About

I'm an IT support specialist with close to 15 years of experience, learning Python by building this. I use AI as a coding tutor, and I type, test, and debug the code myself.

## License

Copyright (c) 2026 Resty Manuel. All rights reserved.
Want to use PATCHWISE at your company? Contact me first: ba5h5h3ll@protonmail.com
