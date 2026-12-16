# Priority record — Prefect Webhook SSRF hardening bypass via RFC 6598 (RT-01)

Private authorship and first-disclosure record for later publication. This is a
local draft and is **not yet citation-ready**: the repository has not been
published and no vendor notification has been sent. Add the public repository
URL and independent timestamp anchors when they exist.

| Field | Value |
|---|---|
| Finding | Webhook SSRF protection bypass via RFC 6598 CGNAT addresses -> metadata/internal-service access with response exfiltration |
| Finding ID | RT-01 (primary); RT-02 informational hardening gap |
| Affected | `PrefectHQ/prefect` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` (`prefect` 3.9.0); current `main` HEAD at assessment time was the same commit |
| Reporter | Teycir (<https://github.com/Teycir>) |
| Public report | Not published — private local staging |
| Vendor notified | Not yet — intended channel is GitHub private security advisory per `SECURITY.md` |
| This repository public | Not published |
| CVE | none assigned or recorded |
| CNA | none selected or contacted |
| CNA status request | not applicable |
| Advisory source | `cve-submission/advisory.md` — sha256 `410bf31c6f8f1b3c71e5ee8b0c0dcb4d852bc0dd706f8617b15bb93d9cb371fa` |
| Full report | `cve-submission/report_20261216_170756.md` — sha256 `3f6394ff50bd7b1e642e9735e52f8988e3fd176dc0fb3ecb3255b0604701ccb3` |

## Basis for priority

- The report was generated in the local authorized lab on 2026-12-16 at
  17:07:56Z and last amended at 17:11:41Z, before any vendor contact or public
  disclosure. The archived report hash pins the full text.
- The advisory draft hash pins the submission text; update that hash if the
  advisory changes.
- No vendor notification, CNA submission, or public artifact has been sent or
  published. The vendor notice must predate any later public artifact; archive
  it with its Message-ID or advisory reference in `disclosure/contact-log.md`.
- No public repository URL or independent timestamp exists yet. Wayback and
  Software Heritage anchors must be added under `priority-anchors/` only after
  publication.

## Independent timestamps

- None yet. The repository is private local staging and has not been published.

## Not claimed

- No CVE ID, no GHSA advisory, no vendor acknowledgement, and no public
  disclosure.
- No CNA has been selected or contacted; no CVE ID is reserved.
- Severity ratings are the reporter's own and are not vendor-confirmed.
