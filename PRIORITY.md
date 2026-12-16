# Priority record — Prefect Webhook SSRF hardening bypass via RFC 6598 (RT-01)

Private authorship and first-disclosure record for later publication. This is a
local draft and is **not yet citation-ready**: the repository has not been
published. A private vendor report was submitted on 2026-12-16
(GHSA-c64x-qf9h-cc7g), and a CVE request was submitted to VulnCheck (case
`2cb4e024-7906-4033-9d74-a2da8c0fc86d`), but no public disclosure exists yet.
Add the public repository URL and independent timestamp anchors when they
exist.

| Field | Value |
|---|---|
| Finding | Webhook SSRF protection bypass via RFC 6598 CGNAT addresses -> metadata/internal-service access with response exfiltration |
| Finding ID | RT-01 (primary); RT-02 informational hardening gap |
| Affected | Observed affected versions include `3.0.2`, `3.6.27`, `3.6.28.dev2`, `3.6.28`, `3.9.0`, and `3.9.8`; additional source-inspected affected versions: `3.9.9.dev2` and current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`. Runtime-confirmed on tagged `3.9.8` and current `main`. No fixed version recorded. Not every intermediate release was checked. |
| Reporter | Teycir (<https://github.com/Teycir>) |
| Authoritative submission document | `cve-submission/advisory.md` — sha256 `6ce811824cc1761150418ee79b88c612fe952412fd7b13b07b6af203a0d69d5c` |
| GHSA (private) | GHSA-c64x-qf9h-cc7g — <https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g> — submitted 2026-12-16; not published |
| Public report | Not published — private local staging |
| Vendor notified | Yes — private GitHub security advisory **GHSA-c64x-qf9h-cc7g** submitted to `PrefectHQ/prefect` on 2026-12-16 (recorded 18:53Z): <https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g> |
| This repository public | Not published |
| CVE | none assigned or recorded |
| Related CVE | CVE-2026-7724 (DNS-rebinding TOCTOU; not a duplicate) |
| CNA | VulnCheck (sole selected CNA); reporter handles vendor disclosure |
| CNA status request | submitted 2026-12-16 (recorded 19:08Z) — VulnCheck reference `2cb4e024-7906-4033-9d74-a2da8c0fc86d`; no CVE assigned yet |
| Errata | `cve-submission/errata-20261216.md` — sha256 `96cb3b8761b89fc1a22312ffe4cf4752582f266e9b93a7af442c557338a60d71` |
| Historical full report | `cve-submission/archive/report_20261216_170756.md` — sha256 `3f6394ff50bd7b1e642e9735e52f8988e3fd176dc0fb3ecb3255b0604701ccb3` |

## Basis for priority

- The report was generated in the local authorized lab on 2026-12-16 at
  17:07:56Z and last amended at 17:11:41Z, before any vendor contact or public
  disclosure. The archived report hash pins the full text.
- The v0.1 report's `7.2` and `7.9` scores were wrong and its `prefect 3.9.0`
  label for commit `9b541` was a local fallback version label. The corrections
  are recorded in `cve-submission/errata-20261216.md`; the archived report is
  unchanged under `cve-submission/archive/`.
- Tagged 3.9.8 runtime proof was captured on 2026-12-16 at
  17:46:11Z–17:46:26Z. Version and duplicate checks were captured at
  17:48Z–17:53Z. Default-binding evidence was captured at 18:06:59Z. The v0.4
  cleanup at 18:31:25Z fixed the PoC version label, added the RFC 6598
  security-contract section, removed live-metadata reproduction wording, and
  regenerated pinned hashes. See `evidence/v0.2-version-sweep/` and
  `evidence/v0.3-review/`.
- The advisory hash pins the authoritative submission text; update that hash if
  the advisory changes.
- A private vendor report was submitted on 2026-12-16 as
  GHSA-c64x-qf9h-cc7g and archived under `disclosure/sent/GHSA-c64x-qf9h-cc7g/`;
  the reference is recorded in `disclosure/contact-log.md`. The vendor notice
  predates any later public artifact. A CVE request was submitted to VulnCheck
  (sole selected CNA) on 2026-12-16 (recorded 19:08Z), reference
  `2cb4e024-7906-4033-9d74-a2da8c0fc86d`; reporter handles vendor disclosure.
  No public artifact has been published.
- No public repository URL or independent timestamp exists yet. Wayback and
  Software Heritage anchors must be added under `priority-anchors/` only after
  publication.

## Independent timestamps

- None yet. The repository is private local staging and has not been published.

## Not claimed

- No CVE ID, no public GHSA advisory, no vendor acknowledgement, and no public
  disclosure. A private GHSA (GHSA-c64x-qf9h-cc7g) was submitted to the vendor.
- No CVE ID is assigned or reserved. VulnCheck is the sole selected CNA and
  the CVE request is pending under reference
  `2cb4e024-7906-4033-9d74-a2da8c0fc86d`.
- Severity ratings are the reporter's own and are not vendor-confirmed.
- No actual Alibaba Cloud credential theft was demonstrated.
