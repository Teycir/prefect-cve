# Disclosure contact log — Prefect Webhook SSRF bypass (RT-01)

Target: `PrefectHQ/prefect` at tagged `3.9.8` (commit `ecfab591d70a5cb2a56c840c1345961e23fef8a4`) and current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`.
Channel: Prefect `SECURITY.md` directs private reports to GitHub's security advisory feature: <https://github.com/PrefectHQ/prefect/security/advisories/new>. Do not open a public issue.

**Status: private report submitted; follow-up email sent; CVE requested from VulnCheck.** On 2026-12-16 (recorded 18:53Z), the vendor report was submitted through GitHub's private security advisory feature as **GHSA-c64x-qf9h-cc7g**: <https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g>. On 2026-12-16 at 18:59:51Z, a follow-up email was sent from `teycir@protonmail.com` to `bugbounty@prefect.io` and `security@prefect.io` with the GHSA link and the private repository link. On 2026-12-16 (recorded 19:08Z), a CVE request was submitted to VulnCheck (the selected sole CNA) with reference **2cb4e024-7906-4033-9d74-a2da8c0fc86d**. The vendor disclosure is handled by the reporter, not by VulnCheck. The advisory is private and not published. No vendor acknowledgement has been received. No CVE is assigned yet.

| # | Contact | Address | Purpose | Status | Date (UTC) | Reference |
|---|---------|---------|---------|--------|------------|-----------|
| 1 | Prefect security | GitHub private security advisory | Vendor report for RT-01 | sent (private; not public) | 2026-12-16 (recorded 18:53Z) | GHSA-c64x-qf9h-cc7g — <https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g> |
| 2 | Prefect security | `bugbounty@prefect.io`, `security@prefect.io` | Follow-up email with GHSA link and private PoC repository link | sent | 2026-12-16T18:59:51Z | `sent/GHSA-c64x-qf9h-cc7g/email-20261216T185951Z.eml` · Message-ID `<guwSFz2flJU9lpuaO1kc8rGCTvrwQpXCR0edbG6laQnYJlagygrvRcnf8CUtRS91qSJDOiOY-uANcl_ws5SXgnfZIdxzUjNSJqN7FoxXcbI=@protonmail.com>` |
| 3 | VulnCheck (CNA) | <https://www.vulncheck.com/advisories/report> | CVE assignment request only; reporter handles vendor disclosure | submitted | 2026-12-16 (recorded 19:08Z) | VulnCheck reference `2cb4e024-7906-4033-9d74-a2da8c0fc86d` |

## Timeline

| UTC | Event | Reference |
|---|---|---|
| 2026-12-16 (recorded 18:53Z) | Private GitHub security advisory submitted to PrefectHQ/prefect | GHSA-c64x-qf9h-cc7g — <https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g> |
| 2026-12-16T18:59:51Z | Follow-up email sent to `bugbounty@prefect.io` and `security@prefect.io` with GHSA and private repository links | `sent/GHSA-c64x-qf9h-cc7g/email-20261216T185951Z.eml` |
| 2026-12-16 (recorded 19:08Z) | CVE request submitted to VulnCheck (sole selected CNA); reporter handles vendor disclosure | VulnCheck reference `2cb4e024-7906-4033-9d74-a2da8c0fc86d` |
| — | Vendor acknowledgement | not received |
| — | CVE assignment | requested from VulnCheck; no CVE assigned yet |
| — | Public advisory or fix | not published |

## Sent archive

- `sent/GHSA-c64x-qf9h-cc7g/advisory.md` — advisory text submitted (`cve-submission/advisory.md` copy).
- `sent/GHSA-c64x-qf9h-cc7g/github-security-advisory-v0.4.md` — submitted cover text copy.
- `sent/GHSA-c64x-qf9h-cc7g/email-20261216T185951Z.eml` — sent follow-up email (from `teycir@protonmail.com` to `bugbounty@prefect.io` and `security@prefect.io`), sha256 `13a6ca8af8c68b7c4b45bd18bde157dbfc1709587691465e4860b0faeda1f5b8`.
- `sent/GHSA-c64x-qf9h-cc7g/SUBMISSION.txt` — reference, channel, and recorded time.
- `sent/vulncheck-2cb4e024-7906-4033-9d74-a2da8c0fc86d/SUBMISSION.txt` — VulnCheck CVE request reference and recorded time.

## Intended sequence

1. [x] Confirm the current Prefect security policy and advisory submission channel.
2. [x] Submit the authoritative advisory (`cve-submission/advisory.md`) and draft cover text (`disclosure/drafts/github-security-advisory-v0.4.md`) through GitHub's private security advisory feature.
3. [x] Archive the sent advisory, submission text, and reference under `disclosure/sent/GHSA-c64x-qf9h-cc7g/`.
4. [x] Selected one CNA (VulnCheck) for the CVE request only. Do not file with more than one CNA for the same finding.
5. [ ] Do not push or publish this repository until a CVE record is published or a vendor fix is released with agreed disclosure.

## Watch items

- [x] Prepare v0.4 private report draft (local only)
- [x] Submit private report to Prefect — GHSA-c64x-qf9h-cc7g
- [x] Send follow-up email with GHSA and private repository links — 2026-12-16T18:59:51Z
- [ ] Record vendor acknowledgement / case reference
- [ ] Decide publication timing with the vendor
- [x] Select one CNA and record the case reference — VulnCheck, `2cb4e024-7906-4033-9d74-a2da8c0fc86d`
- [ ] Record CVE assignment from VulnCheck (case `2cb4e024-7906-4033-9d74-a2da8c0fc86d`)
- [ ] Re-verify PoCs against any fixed version
- [ ] Update `advisory.json`, `README.md`, `AGENTS.md`, and this log when a CVE or fix exists
