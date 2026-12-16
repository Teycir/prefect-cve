# Disclosure contact log — Prefect Webhook SSRF bypass (RT-01)

Target: `PrefectHQ/prefect` at commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` (`prefect` 3.9.0).
Channel: Prefect `SECURITY.md` directs private reports to GitHub's security advisory feature: <https://github.com/PrefectHQ/prefect/security/advisories/new>. Do not open a public issue.

**Status: no contact sent.** As of 2026-12-16, no vendor notification, GitHub Security Advisory, or CNA submission has been recorded.

| # | Contact | Address | Purpose | Status | Date (UTC) | Reference |
|---|---------|---------|---------|--------|------------|-----------|
| — | Prefect security | GitHub private security advisory | Vendor report for RT-01 | not sent | — | — |
| — | CNA | not selected | CVE assignment request | not started | — | — |

## Intended sequence

1. Confirm the current Prefect security policy and advisory submission channel.
2. Send the private report package to Prefect through GitHub's private security advisory feature.
3. Archive the sent advisory, submission text, report, and evidence hashes.
4. Only after vendor contact and a publication decision, choose one CNA per the cve-filing exclusivity rules. Do not file with multiple CNAs for the same finding.
5. Do not push or publish this repository until a CVE record is published or a vendor fix is released with agreed disclosure.

## Watch items

- [ ] Submit private report to Prefect
- [ ] Record vendor acknowledgement / case reference
- [ ] Decide publication timing with the vendor
- [ ] Select one CNA if a CVE is requested; record the case reference
- [ ] Re-verify PoCs against any fixed version
- [ ] Update `advisory.json`, `README.md`, `AGENTS.md`, and this log when a CVE or fix exists
