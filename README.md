# PATCHWISE

Defensive vulnerability intel and patch validation tool, built in Python.

PATCHWISE looks up a CVE in the National Vulnerability Database, rates its severity, and labels fix and exploit links (exploit links are defanged so they can't be clicked). Next up: testing patches in an isolated Proxmox lab, then AI-assisted risk scoring. It will never patch production on its own.

Usage: python nvd.py CVE-ID (example: python nvd.py CVE-2021-44228)

Status: Phase 1, learning Python while I build.


## License

Copyright (c) 2026 Resty Manuel. All rights reserved.
Want to use PATCHWISE at your company? Contact me first: ba5h5h3ll@protonmail.com
