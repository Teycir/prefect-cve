# AGENTS.md

Entry point for agents working with `Teycir/prefect-cve`. Machine-readable facts are in [`advisory.json`](advisory.json); this file says where things are and how to treat them. Facts come from this repository's own files and are current as of 2026-12-16.

## Summary

- **Title:** prefect: Webhook SSRF hardening bypass via RFC 6598 CGNAT addresses (RT-01)
- **Product:** PrefectHQ/prefect (`prefect`) (https://github.com/PrefectHQ/prefect)
- **Authoritative submission document:** `cve-submission/advisory.md`. Supporting documents: errata, plain-language narrative, attacker cost, range verification, and manifest. The v0.1 report is historical only under `cve-submission/archive/`.
- **Issue:** `Webhook.allow_private_urls=false` rejects only addresses for which Python reports `ip.is_private == True`. The RFC 6598 Shared Address Space `100.64.0.0/10` reports `is_private=False` / `is_global=False`, so it passes pre-flight and connection-time SSRF validation. The `call-webhook` automation action returns `response_body` in `prefect.automation.action.executed`, turning the blind SSRF into response exfiltration. The exact Alibaba Cloud ECS metadata IP `100.100.100.200` is inside that range. The setting's field description and the `validate_restricted_url` docstring describe an SSRF control for internal services; RFC 6598 is Shared Address Space and is not globally routable. `ip.is_private` is an implementation detail, not a complete restricted-address policy. A separate informational finding (RT-02): the Webhook block default `allow_private_urls=true` permits loopback SSRF.
- **Affected:** Observed affected versions include `3.0.2`, `3.6.27`, `3.6.28.dev2`, `3.6.28`, `3.9.0`, and `3.9.8`. Additional source-inspected affected versions: `3.9.9.dev2` and current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`. Runtime-confirmed on tagged `3.9.8` (commit `ecfab591d70a5cb2a56c840c1345961e23fef8a4`) and current `main`. Tags `3.0.0` and `3.0.1` lack the Webhook `allow_private_urls` setting. Not every intermediate release was checked. No fixed version recorded. Commit `9b541` reports `3.9.0` only from the local editable install's fallback version configuration; it is not the `3.9.0` tag.
- **Privilege prerequisite:** The attacker must be able to create Webhook block documents and automations and read the resulting automation action events.
- **Fix status:** No fix recorded; tag `3.9.8` and main commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` still check only `ip.is_private` (PRIORITY.md). The CVE-2026-7724 fix added connection-time validation but not RFC 6598 coverage.
- **CVE:** None assigned or recorded. Related CVE: CVE-2026-7724 (not a duplicate).
- **Disclosure:** Private vendor report submitted on 2026-12-16 through GitHub's private security advisory feature: **GHSA-c64x-qf9h-cc7g** (<https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g>). The advisory is private and not published. Draft cover text is at `disclosure/drafts/github-security-advisory-v0.4.md`; sent archive is at `disclosure/sent/GHSA-c64x-qf9h-cc7g/`. A follow-up email was sent on 2026-12-16T18:59:51Z to `bugbounty@prefect.io` and `security@prefect.io` with the GHSA link and private repository link (`disclosure/sent/GHSA-c64x-qf9h-cc7g/email-20261216T185951Z.eml`). A CVE request was submitted to VulnCheck (sole selected CNA) on 2026-12-16 (recorded 19:08Z), reference `2cb4e024-7906-4033-9d74-a2da8c0fc86d`; no CVE assigned yet and the reporter handles vendor disclosure. Do not open a public issue. This repository is private/local staging only.
- **Status:** v0.4 package verified in a local authorized lab; private GHSA submitted 2026-12-16; no CVE recorded; not published.

## Findings

| ID | Finding | Severity | CVSS 3.1 | Status |
|---|---|---|---|---|
| RT-01 | Webhook SSRF protection bypass via RFC 6598 CGNAT addresses -> metadata/internal-service access with response exfiltration | High | 8.6 `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N` for an unauthenticated, network-reachable self-hosted deployment | Confirmed locally 2026-12-16 on main and 3.9.8; no vendor acknowledgement or CVE |
| RT-02 | Insecure default `allow_private_urls=true` in Webhook block permits loopback SSRF and response exfiltration | Informational | 0.0 (if treated as a vulnerability in an unauthenticated reachable deployment: 8.6, same vector as RT-01) | Confirmed informational; documented default behavior |

- RT-01: `PREFECT_SERVER_API_HOST` defaults to `127.0.0.1`. The 8.6 score assumes the operator exposed the API over a network; a loopback-only API would not have `AV:N`. Alternates: `7.7` (`PR:L`) when an external auth layer limits the attacker to a lower-privilege principal; `6.8` (`PR:H`) when the attacker must obtain the single shared built-in Basic Auth credential. The old `7.2` and `7.9` values are void.
- RT-01 `C:H` is justified by the potential disclosure of sensitive internal service responses reachable from the server, not by a claim of actual Alibaba Cloud credential theft. Real metadata credential retrieval was not tested.
- RT-02: recorded separately as a hardening gap, not as the primary vulnerability. It demonstrates the response-exfiltration path with the documented default setting.

## Where to look

Read in this order: `advisory.json`, `cve-submission/advisory.md`, `README.md`, `PRIORITY.md`, `cve-submission/errata-20261216.md`.

| Path | Contents |
|---|---|
| `cve-submission/advisory.md` | Authoritative submission advisory |
| `PRIORITY.md` | Authorship / first-disclosure record; local-only, VulnCheck CVE request pending, no CVE assigned |
| `README.md` | Overview: timeline, findings table, reproduce steps |
| `cve-submission/` | Advisory, errata, narrative, cost analysis, range verification, manifest, PoC copies |
| `cve-submission/archive/` | Historical v0.1 report, unchanged; not the submission advisory |
| `disclosure/` | Contact log, draft cover text, and sent/received archives |
| `evidence/` | Original captured results, logs, validation output, and manifest |
| `evidence/v0.2-version-sweep/` | Version sweep, 3.9.8 runtime proof, auth excerpts, duplicate analysis, provenance, checksums |
| `evidence/v0.3-review/` | Default API bind evidence from tag 3.9.8 and main, with checksums |
| `pocs/` | Self-contained exploit, one-command reproduction wrapper, and standalone listener |
| `priority-anchors/` | Independent timestamp anchors (none yet) |
| `submission/` | Submission notes; private GHSA submitted and VulnCheck CVE request submitted |

## Integrity

Checksum manifests, checked from the repository root on 2026-12-16:

- `evidence/SHA256SUMS.txt`: covers the original archived `evidence/` files and the top-level `pocs/` copies; verify with `sha256sum -c evidence/SHA256SUMS.txt`.
- `evidence/v0.2-version-sweep/SHA256SUMS.txt`: covers the v0.2 evidence; verify with `sha256sum -c evidence/v0.2-version-sweep/SHA256SUMS.txt`.
- `evidence/v0.3-review/SHA256SUMS.txt`: covers the v0.3 default-binding evidence; verify with `sha256sum -c evidence/v0.3-review/SHA256SUMS.txt`.

v0.4 is a documentation and PoC cleanup with no new evidence files. `pocs/reproduce_rt01.sh` was not in an existing checksum manifest and was updated together with `cve-submission/pocs/reproduce_rt01.sh`.

The archived v0.1 report hash is unchanged: `3f6394ff50bd7b1e642e9735e52f8988e3fd176dc0fb3ecb3255b0604701ccb3`.

## Rules

- `cve-submission/advisory.md`, `advisory.json`, and this repository's files are the source of truth for CVE ID, CVSS and status. A null or empty CVE means none is recorded here. Never infer or invent a CVE ID or score. If another document disagrees, report the discrepancy instead of choosing a side. The archived report is v0.1; the errata supersede its wrong `7.2`/`7.9` scores and its `3.9.0` label for commit `9b541`.
- Do not edit, rename or regenerate files covered by an existing checksum manifest, or archived/sent disclosure material (`evidence/` original and v0.2 files, `pocs/exploit_ssrf.py`, `pocs/ssrf_listener.py`, `disclosure/sent/`, signed manifests). New v0.3 evidence has its own manifest.
- Relocated historical reports stay unchanged under `cve-submission/archive/`.
- PoCs are research artefacts for authorized testing of systems you own or have permission to test. Do not run them against third parties.
- Keep this repository local/private. No public push, public repository, or public PoC release before a CVE record is published (or a vendor fix is released with agreed disclosure). Do not open a public Prefect issue for this finding.
- The CVE ID, when one exists, must come from a published CVE record. No CVE ID is currently assigned or recorded here.
