# AGENTS.md

Entry point for agents working with `Teycir/prefect-cve`. Machine-readable facts are in [`advisory.json`](advisory.json); this file says where things are and how to treat them. Facts come from this repository's own files and are current as of 2026-12-16.

## Summary

- **Title:** prefect: Webhook SSRF hardening bypass via RFC 6598 CGNAT addresses (RT-01)
- **Product:** PrefectHQ/prefect (`prefect` 3.9.0) (https://github.com/PrefectHQ/prefect)
- **Issue:** `Webhook.allow_private_urls=false` rejects only addresses for which Python reports `ip.is_private == True`. The RFC 6598 Shared Address Space `100.64.0.0/10` reports `is_private=False` / `is_global=False`, so it passes both pre-flight and connection-time SSRF validation. The `call-webhook` automation action returns `response_body` in `prefect.automation.action.executed`, turning the blind SSRF into response exfiltration. The exact Alibaba Cloud ECS metadata IP `100.100.100.200` is inside that range. A separate informational finding (RT-02): the Webhook block default `allow_private_urls=true` permits loopback SSRF.
- **Affected:** Tested at commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` (`prefect` 3.9.0), which was also current `main` HEAD at assessment time. No fixed version recorded.
- **Fix status:** No fix recorded; commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` still checks only `ip.is_private` (PRIORITY.md)
- **CVE:** None assigned or recorded.
- **Disclosure:** No vendor or CNA submission recorded. Intended channel is GitHub's private security advisory feature per `SECURITY.md`; do not open a public issue. This repository is private/local staging only.
- **Status:** FINAL report verified in a local authorized lab; no CVE recorded; not published.

## Findings

| ID | Finding | Severity | CVSS 3.1 | Status |
|---|---|---|---|---|
| RT-01 | Webhook SSRF protection bypass via RFC 6598 CGNAT addresses -> metadata/internal-service access with response exfiltration | High | 7.2 `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N` | Confirmed locally 2026-12-16; no vendor acknowledgement or CVE |
| RT-02 | Insecure default `allow_private_urls=true` in Webhook block permits loopback SSRF and response exfiltration | Informational | 0.0 (if treated as a vulnerability: 7.2, same vector as RT-01) | Confirmed informational; documented default behavior |

- RT-01: `7.2` assumes an API principal able to create block documents and automations. If the self-hosted API is unauthenticated (no `PREFECT_SERVER_API_AUTH_STRING` configured), the same vector is `7.9` with `PR:N`.
- RT-02: recorded separately as a hardening gap, not as the primary vulnerability. It demonstrates the response-exfiltration path with the documented default setting.

## Where to look

Read in this order: `advisory.json`, `README.md`, `PRIORITY.md`, `cve-submission/advisory.md`.

| Path | Contents |
|---|---|
| `PRIORITY.md` | Authorship / first-disclosure record; currently local-only with no CVE or CNA |
| `README.md` | Overview: timeline, findings table, reproduce steps |
| `cve-submission/` | Submission-ready advisory, narrative, cost analysis, range verification, report copy, PoC copies, manifest |
| `disclosure/` | Contact log and sent/received/draft archive directories |
| `evidence/` | Captured transcripts, JSON results, listener logs, source-validation output, manifest |
| `pocs/` | Self-contained exploit, one-command reproduction wrapper, and standalone listener |
| `priority-anchors/` | Independent timestamp anchors (none yet) |
| `submission/` | Vendor/CNA submission material (none yet) |

## Integrity

Checksum manifest, checked from the repository root on 2026-12-16:

- `evidence/SHA256SUMS.txt`: covers the archived `evidence/` files and the top-level `pocs/` copies; verify with `sha256sum -c evidence/SHA256SUMS.txt` from the repository root.

## Rules

- `advisory.json` and this repository's files are the source of truth for CVE ID, CVSS and status. A null or empty CVE means none is recorded here. Never infer or invent a CVE ID or score. If another document disagrees, report the discrepancy instead of choosing a side.
- Do not edit, rename or regenerate files covered by a checksum manifest, or archived/sent disclosure material (`evidence/`, `pocs/`, `disclosure/`, signed manifests).
- PoCs are research artefacts for authorized testing of systems you own or have permission to test. Do not run them against third parties.
- Keep this repository local/private. No public push, public repository, or public PoC release before a CVE record is published (or a vendor fix is released with agreed disclosure). The full exploit package is private until publication; never open a public Prefect issue for this finding.
- The CVE ID, when one exists, must come from a published CVE record. No CVE ID is currently assigned or recorded here.
