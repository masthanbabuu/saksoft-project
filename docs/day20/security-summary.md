# Day 20 Security Verification

Image: fde-service:day20
Image ID: 48b92ef3f1e1

- Critical findings: 0
- High findings: 54
- Debian findings: 53, no fixed versions reported.
- Python finding: setuptools CVE-2025-47273.
- Runtime inspection found no installed setuptools.
- Setuptools scanner finding requires further investigation.
- pip upgraded to 26.3.
- Non-root runtime user configured.
- Remaining risks require reviewer approval.
- Production security approval is pending.

## Final verification - 30 November 2026

- Final Docker image scan completed.
- Critical vulnerabilities: 0.
- High vulnerabilities: 54.
- Debian findings: 53, no fixed versions listed.
- Setuptools finding: CVE-2025-47273.
- Setuptools was not detected in the checked runtime locations.
- Scanner finding remains open pending investigation.
- Reader and admin document permissions passed.
- Parcel ownership security passed.
- n8n end-to-end retrieval test passed.
- Final security clearance requires reviewer approval.

## Day 20 Final Verification

- API and Knowledge Assistant UI: PASSED
- Reader and admin permissions: PASSED
- Parcel ownership security: PASSED
- n8n integration: PASSED
- Automated tests: 64 PASSED
- Ruff and Pyright: PASSED
- Docker health and readiness: PASSED
- Critical vulnerabilities: 0
- High vulnerabilities: 54
- Debian findings: 53, no fixes listed
- Setuptools finding: runtime package not detected
- Security findings remain open
- Reviewer approval pending
