# prefect-cve — RT-01 proof pack

> **PRIVATE STAGING — do not push or publish.** No CVE has been assigned or recorded. A private vendor report was submitted to Prefect on 2026-12-16: [GHSA-c64x-qf9h-cc7g](https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g) (not published). Per the disclosure policy, the full PoC package stays private until a CVE record is published or a vendor fix is released with agreed disclosure.

CVE submission staging pack for a confirmed SSRF hardening bypass in
[PrefectHQ/prefect](https://github.com/PrefectHQ/prefect). The finding was
reproduced end-to-end on current `main` at commit
`9b541bce1baf48c1cfb4807a258a740aa813fc12` and on tagged release `3.9.8`
(commit `ecfab591d70a5cb2a56c840c1345961e23fef8a4`). No target source was modified.

> **v0.2 corrections (2026-12-16):** The earlier CVSS values `7.2` and `7.9` were wrong. The primary score is **8.6**. Commit `9b541` reports `3.9.0` only from the local editable install's fallback version configuration; it is not tag `3.9.0`. See [errata](cve-submission/errata-20261216.md).
>
> **v0.4 pre-disclosure package (2026-12-16):** The only authoritative submission document is [cve-submission/advisory.md](cve-submission/advisory.md). The historical v0.1 report is unchanged under [cve-submission/archive/](cve-submission/archive/).
>
> **v0.4 pre-disclosure cleanup (2026-12-16):** Fixed the PoC version label, added the RFC 6598 security-contract section and lab-only reproduction wording, and regenerated pinned hashes. The cover text at [disclosure/drafts/github-security-advisory-v0.4.md](disclosure/drafts/github-security-advisory-v0.4.md) was submitted privately on 2026-12-16 as [GHSA-c64x-qf9h-cc7g](https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g); the advisory is not published.

## Contents

- [Contents](#contents)
- [Timeline](#timeline)
- [Vulnerabilities found](#vulnerabilities-found)
- [The bug, simply](#the-bug-simply)
- [Attack path](#attack-path)
- [Potential harm](#potential-harm)
- [Affected](#affected)
- [Severity](#severity)
- [What is proven](#what-is-proven)
- [Repo layout](#repo-layout)
- [Reproduce](#reproduce)
- [Report metadata](#report-metadata)
- [Disclosure status](#disclosure-status)
- [Evidence](#evidence)
- [License](#license)

## Timeline

| UTC | Event | Proof |
|---|---|---|
| 2026-12-16T17:02:31Z–17:02:41Z | Webhook block with `allow_private_urls=false` reaches listener via RFC 6598 generic CGNAT address `100.64.0.1` | [report](cve-submission/archive/report_20261216_170756.md) · [evidence/exploit_cgnat_bypass_result.json](evidence/exploit_cgnat_bypass_result.json) |
| 2026-12-16T17:02:38Z | RT-02 default `allow_private_urls=true` reaches loopback listener and returns secret in action event | [evidence/exploit_default_allow_private_result.json](evidence/exploit_default_allow_private_result.json) |
| 2026-12-16T17:02:59Z–17:03:01Z | RT-01 exact Alibaba metadata IP `100.100.100.200` reaches listener with `allow_private_urls=false`; response body with secret returned in `prefect.automation.action.executed` | [evidence/exploit_alibaba_metadata_ip_result.json](evidence/exploit_alibaba_metadata_ip_result.json) |
| 2026-12-16T17:02:41Z | Negative control: `127.0.0.1` with `allow_private_urls=false` is rejected; no listener hit | [evidence/exploit_loopback_blocked_control.json](evidence/exploit_loopback_blocked_control.json) |
| 2026-12-16T17:07:56Z | Final report generated | [report](cve-submission/archive/report_20261216_170756.md) |
| 2026-12-16T17:11:41Z | Duplicate check recorded; no matching public issue, PR, or CVE found for the RFC 6598 bypass | [report §5.3](cve-submission/archive/report_20261216_170756.md) |
| 2026-12-16T17:27:26Z–17:27:55Z | One-command reproduction wrapper passes all four end-to-end cases (RT-01 pair, RT-02 default, blocked-loopback control) and cleans up server/loopback aliases | [pocs/reproduce_rt01.sh](pocs/reproduce_rt01.sh) |
| 2026-12-16T17:46:11Z–17:46:26Z | Tagged Prefect 3.9.8 runtime proof: wrapper passes all four cases (RT-01 pair, RT-02 default, blocked-loopback control) | [summary](evidence/v0.2-version-sweep/runtime-3.9.8/summary.md) · [version matrix](evidence/v0.2-version-sweep/version-matrix.md) |
| 2026-12-16T17:48Z–17:53Z | v0.2 version sweep, auth check, and duplicate analysis recorded; scores and version label corrected | [errata](cve-submission/errata-20261216.md) · [duplicate analysis](evidence/v0.2-version-sweep/duplicate-analysis.md) |
| 2026-12-16T18:06:59Z | v0.3 default-binding evidence captured; historical report archived; version wording, privilege prerequisite, CVSS rationale, remediation tests, and submission draft updated | [default-binding evidence](evidence/v0.3-review/default-binding.txt) · [draft](disclosure/drafts/github-security-advisory-v0.4.md) |
| 2026-12-16T18:31:25Z | v0.4 cleanup: PoC version label fixed; security-contract and restricted-address wording added; live-metadata wording removed; pinned hashes regenerated | [advisory](cve-submission/advisory.md) · [draft](disclosure/drafts/github-security-advisory-v0.4.md) |
| 2026-12-16 (recorded 18:53Z) | Vendor notification submitted: private GitHub security advisory created | [GHSA-c64x-qf9h-cc7g](https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g) · [disclosure/contact-log.md](disclosure/contact-log.md) |
| 2026-12-16T18:59:51Z | Follow-up email sent to `bugbounty@prefect.io` and `security@prefect.io` with the GHSA link and the private PoC repository link | [email](disclosure/sent/GHSA-c64x-qf9h-cc7g/email-20261216T185951Z.eml) · [disclosure/contact-log.md](disclosure/contact-log.md) |
| 2026-12-16 (recorded 19:08Z) | CVE request submitted to VulnCheck (sole selected CNA); reporter handles vendor disclosure | VulnCheck reference `2cb4e024-7906-4033-9d74-a2da8c0fc86d` · [disclosure/contact-log.md](disclosure/contact-log.md) |

## Vulnerabilities found

| ID | Vulnerability | Severity | CVSS 3.1 | Status |
|---|---|---|---|---|
| RT-01 | Webhook SSRF protection bypass via RFC 6598 CGNAT addresses → metadata/internal-service access with response exfiltration | High | 8.6 `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N` (unauthenticated, network-reachable self-hosted deployment; non-default API exposure) | Confirmed locally on main and 3.9.8; no vendor acknowledgement or CVE |
| RT-02 | Insecure default `allow_private_urls=true` permits loopback SSRF and response exfiltration | Informational | 0.0 (if treated as a vulnerability in an unauthenticated reachable deployment: 8.6, same vector) | Confirmed informational; documented default |
| — | OBS-01: actual Alibaba metadata service not contacted; exact IP emulated on loopback | Informational | — | Lab constraint |
| — | OBS-02: unauthenticated self-hosted API alone not counted as a separate finding | Informational | — | Deployment/configuration context |

Authoritative submission advisory: [`cve-submission/advisory.md`](cve-submission/advisory.md) · Corrections: [`cve-submission/errata-20261216.md`](cve-submission/errata-20261216.md) · Historical v0.1 report (not the submission advisory): [`cve-submission/archive/report_20261216_170756.md`](cve-submission/archive/report_20261216_170756.md) · Contact log: [`disclosure/contact-log.md`](disclosure/contact-log.md)

## The bug, simply

Prefect lets an operator harden Webhook blocks with
`allow_private_urls=false`, intending to stop server-side requests to private
or internal addresses. Prefect's check only rejects addresses where Python's
`ipaddress` module says `is_private == True`.

Python 3.12 does not mark the RFC 6598 Shared Address Space `100.64.0.0/10`
as private. It marks those addresses `is_private=False` and
`is_global=False`. Prefect therefore accepts URLs such as
`http://100.100.100.200/...` (Alibaba Cloud ECS metadata) and
`http://100.64.0.1/...` even with the hardening enabled. The `call-webhook`
automation action then stores up to 1000 characters of the HTTP response in
the automation event, so the attacker can read the response through the
events API.

The setting name and the `validate_restricted_url` docstring describe an SSRF
control for private or internal services, including cloud metadata and
in-cluster services. RFC 6598 is Shared Address Space: not public Internet
space and used for internal connectivity. `ip.is_private` is only an
implementation detail, not a complete restricted-address policy.

## Attack path

**Privilege prerequisite:** The attacker must be able to create Webhook block documents and automations and read the resulting automation action events. The default API bind is `127.0.0.1`; a remote attacker needs the operator to expose the API, for example with `--host 0.0.0.0`, a reverse proxy, or port publishing. With no auth string, a network-reachable API requires no credentials. The built-in Basic Auth option is one shared credential; a lower-privileged identity applies only behind external auth.

```text
Network-reachable API client with block/automation/event permissions
  -> POST /api/block_documents/  (Webhook block, allow_private_urls=false)
  -> POST /api/automations/      (event trigger -> call-webhook action)
  -> POST /api/events            (trigger matching event)
  -> CallWebhook.act
  -> validate_restricted_url: 100.100.100.200 has is_private=False -> accepted
  -> SSRFProtectedAsyncHTTPTransport: same ip.is_private predicate -> accepted
  -> HTTP request reaches metadata / internal service
  -> response_body copied into prefect.automation.action.executed event
  -> POST /api/events/filter     (attacker reads response body)
```

## Potential harm

- **Confidentiality:** server-side requests to CGNAT/internal services, including the Alibaba Cloud ECS metadata service at `100.100.100.200` and Tailscale or other services in `100.64.0.0/10`.
- **Response disclosure:** the automation event returns up to 1,000 characters of the response body from the destination. Real Alibaba Cloud instance-role credential retrieval was not tested and is conditional on the metadata service accepting the request and on the useful response fitting within that limit.
- **Control bypass:** the attack succeeds specifically when the operator sets `allow_private_urls=false`; the control appears enabled but does not cover this range.
- **API exposure and access:** `PREFECT_SERVER_API_HOST` defaults to `127.0.0.1`, so remote access requires the operator to expose the API. When `PREFECT_SERVER_API_AUTH_STRING` is unset and the API is exposed, any client that can reach it can create the block and automation. The built-in Basic Auth option uses one shared admin credential and has no per-user RBAC in the reviewed path. A lower-privileged identity applies only behind an external auth proxy or custom layer. The attacker must also be able to read the resulting automation action events.
- **Scope:** no filesystem or command execution was demonstrated; this is an SSRF and response-disclosure finding.

## Affected

- **Observed affected versions:** `3.0.2`, `3.6.27`, `3.6.28.dev2`, `3.6.28`, `3.9.0`, and `3.9.8`. Additional source-inspected affected versions: `3.9.9.dev2` and current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`. Not every intermediate release was checked.
- **Runtime-confirmed:** tagged release `3.9.8` (commit `ecfab591d70a5cb2a56c840c1345961e23fef8a4`) and current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`.
- Tags `3.0.0` and `3.0.1` lack the Webhook `allow_private_urls` setting.
- **No fixed version recorded.** The CVE-2026-7724 fix added connection-time validation but kept the `ip.is_private` predicate.
- Full table: [`evidence/v0.2-version-sweep/version-matrix.md`](evidence/v0.2-version-sweep/version-matrix.md).

## Severity

- **High 8.6 (proposed primary)** — `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N` for an unauthenticated, network-reachable self-hosted deployment with `PREFECT_SERVER_API_AUTH_STRING` unset. `PREFECT_SERVER_API_HOST` defaults to `127.0.0.1`; remote exposure needs operator configuration, and a loopback-only API would not have `AV:N`.
- **High 7.7** — `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N` when an external auth layer limits the attacker to a lower-privilege principal that can create blocks and automations and read events.
- **Medium 6.8** — `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:N/A:N` when the attacker must obtain the single shared built-in Basic Auth credential.
- **Informational 0.0** for RT-02 (documented default `allow_private_urls=true`); the old `7.2` and `7.9` values are void.

`C:H` is justified by potential disclosure of sensitive internal service responses reachable from the server, not by a claim of actual Alibaba Cloud credential theft. Real metadata credential retrieval was not tested. See the CVSS rationale in [`cve-submission/advisory.md`](cve-submission/advisory.md).

## What is proven

- `validate_restricted_url` rejects `127.0.0.1` and `169.254.169.254` but accepts `100.64.0.1`, `100.100.100.200`, and `100.127.255.254`; Python reports each accepted address as `is_private=False` and `is_global=False`.
- A Webhook block with `allow_private_urls=false` pointing at `http://100.64.0.1:<port>/...` executes; the listener records the request.
- The exact Alibaba metadata IP `100.100.100.200`, emulated on loopback in the lab, reaches the listener with `allow_private_urls=false`; the response body is returned in `prefect.automation.action.executed`.
- The RT-02 default path (`allow_private_urls=true`) reaches `127.0.0.1` and returns the listener secret in the automation event.
- The loopback negative control with `allow_private_urls=false` produces `prefect.automation.action.failed` with a `ValueError` for the private address and zero listener hits.
- All four cases were repeated successfully on tagged release `3.9.8` at 2026-12-16T17:46:11Z–17:46:26Z; see `evidence/v0.2-version-sweep/runtime-3.9.8/summary.md`.
- `PREFECT_SERVER_API_HOST` defaults to `127.0.0.1` in tag 3.9.8 and current `main`; remote exposure requires operator configuration such as `--host 0.0.0.0`. See `evidence/v0.3-review/default-binding.txt`.

## Repo layout

- `README.md` — this file
- `AGENTS.md` — agent entry point and rules
- `advisory.json` — machine-readable facts
- `PRIORITY.md` — authorship / first-disclosure record (local-only; no CVE)
- `cve-submission/` — authoritative advisory, errata, narrative, cost analysis, range verification, manifest, PoC copies
- `cve-submission/archive/` — historical v0.1 report, unchanged; not the submission advisory
- `disclosure/contact-log.md` — authoritative contact log
- `disclosure/drafts/` — submitted cover text (v0.4), kept for reference
- `disclosure/sent/`, `received/` — archived outbound material (GHSA-c64x-qf9h-cc7g submission and follow-up email); received is empty
- `pocs/` — self-contained exploit, one-command reproduction wrapper, and standalone listener
- `evidence/` — JSON results, listener logs, request/response evidence, validation output, manifest
- `evidence/v0.2-version-sweep/` — version matrix, raw tag sources, 3.9.8 runtime proof, auth excerpts, duplicate analysis, provenance, manifest
- `evidence/v0.3-review/` — default API bind evidence from tag 3.9.8 and main, with manifest
- `cve-submission/errata-20261216.md` — corrections to the archived v0.1 report and advisory
- `priority-anchors/` — independent timestamp anchors (not yet available)
- `submission/` — submission notes; private GHSA submitted and VulnCheck CVE request submitted

## Reproduce

### One-command triage reproduction

From the repository root:

```bash
./pocs/reproduce_rt01.sh --source /path/to/prefect --outdir /tmp/rt01-repro
```

The wrapper starts an isolated unauthenticated Prefect server from the source
checkout bound to `127.0.0.1`, adds `100.100.100.200/32` and `100.64.0.1/32` to
loopback for the run, executes all four cases below, then removes the server
and only the aliases it added. It never contacts a real metadata service.

If `--source` is omitted, the wrapper uses a sibling `../prefect-audit` checkout
when present, otherwise it shallow-clones commit
`9b541bce1baf48c1cfb4807a258a740aa813fc12`. If the source checkout has no
usable `.venv`, the wrapper creates one under the run directory and installs
Prefect from source, which may take a few minutes.

Prerequisites: Linux, Python (3.12 was used for the recorded evidence), and
either root, pre-existing loopback aliases, or Docker for the temporary
`100.100.100.200/32` and `100.64.0.1/32` aliases. The wrapper uses a one-shot
`--cap-add NET_ADMIN` container for the aliases when not root.

With default options, it exits zero only when all four cases pass:

1. RT-01 at `100.100.100.200` with `allow_private_urls=false` — listener hit,
   action executed, secret returned in `response_body`.
2. RT-01 at `100.64.0.1` with `allow_private_urls=false` — same proof.
3. RT-02 at `127.0.0.1` with `allow_private_urls=true` — default loopback path.
4. Negative control: `127.0.0.1` with `allow_private_urls=false` — action
   failed with a private-address error and zero listener hits.

Expected output ends with:

```text
[PASS] 01-rt01-alibaba-100.100.100.200
       listener_hits=1 client=100.100.100.200 action=executed response_body='{"secret": "PREFECT_SSRF_PROOF_...", ...}'
[PASS] 02-rt01-cgnat-100.64.0.1
...
[PASS] 04-control-loopback-blocked
       listener_hits=0 client=- action=failed response_body=''
...
RESULT: PASS — end-to-end RT-01 reproduced
```

Artifacts (four JSON results, stderr files, Prefect server log, and the run
database) are written under `--outdir` in `<outdir>/run.*/`.

Verified end-to-end on 2026-12-16T17:27:26Z–17:27:55Z from the submission copy
(`cve-submission/pocs/reproduce_rt01.sh`) with `--source` omitted: it selected
the sibling `prefect-audit` checkout, all four cases passed, the server exited,
and the temporary loopback aliases were removed.

### Manual reproduction

The equivalent raw steps, if you prefer separate terminals. Prerequisites: a
checkout of Prefect at commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`
or tag `3.9.8`, Python 3.12, and root or Docker for the loopback aliases.

```bash
# --- Terminal 1: prepare and start the isolated self-hosted server ---
AUDIT=/home/teycir/Repos/prefect-audit
cd "$AUDIT"
python3 -m venv .venv
.venv/bin/pip install -e .

PREFECT_HOME=/tmp/opencode/prefect_home \
PREFECT_API_DATABASE_CONNECTION_URL='sqlite+aiosqlite:////tmp/opencode/prefect_test.db' \
PREFECT_SERVER_ANALYTICS_ENABLED=false \
PREFECT_API_URL=http://127.0.0.1:4200/api \
nohup .venv/bin/prefect server start --host 127.0.0.1 --port 4200 --no-ui &
curl -sS http://127.0.0.1:4200/api/ready
```

```bash
# --- Terminal 1 (cont.): emulate metadata and CGNAT addresses on loopback ---
docker run --rm --net=host --cap-add NET_ADMIN alpine:3.20 sh -c \
  'ip addr add 100.100.100.200/32 dev lo; ip addr add 100.64.0.1/32 dev lo'
```

```bash
# --- Terminal 2: run the PoCs from this repository ---
PACK=/home/teycir/Repos/prefect-cve
AUDIT=/home/teycir/Repos/prefect-audit
cd "$PACK"

# Exact Alibaba metadata IP with the hardening enabled
"$AUDIT/.venv/bin/python" pocs/exploit_ssrf.py \
  --prefect-url http://127.0.0.1:4200/api \
  --bind-host 100.100.100.200 \
  --allow-private-urls false \
  --expect executed

# Generic CGNAT address
"$AUDIT/.venv/bin/python" pocs/exploit_ssrf.py \
  --prefect-url http://127.0.0.1:4200/api \
  --bind-host 100.64.0.1 --allow-private-urls false --expect executed

# Informational default path (loopback allowed)
"$AUDIT/.venv/bin/python" pocs/exploit_ssrf.py \
  --prefect-url http://127.0.0.1:4200/api \
  --bind-host 127.0.0.1 --allow-private-urls true --expect executed

# Negative control (loopback rejected with hardening enabled)
"$AUDIT/.venv/bin/python" pocs/exploit_ssrf.py \
  --prefect-url http://127.0.0.1:4200/api \
  --bind-host 127.0.0.1 --allow-private-urls false --expect blocked
```

The exploit script starts its own in-process listener, creates the Webhook block
and automation, posts the trigger event, and prints a JSON result. The
standalone `pocs/ssrf_listener.py` is also included for separate listener use.

Expected positive proof includes a listener hit from client `100.100.100.200`
and a `prefect.automation.action.executed` payload with `status_code: 200` and
`response_body` containing the listener secret. Clean up after testing:

```bash
docker run --rm --net=host --cap-add NET_ADMIN alpine:3.20 sh -c \
  'ip addr del 100.100.100.200/32 dev lo 2>/dev/null || true; \
   ip addr del 100.64.0.1/32 dev lo 2>/dev/null || true'
# then stop the Prefect server process started above
```

## Report metadata

| Field | Value |
|---|---|
| Target | `PrefectHQ/prefect` (open-source, self-hosted server/API) |
| Authoritative advisory | `cve-submission/advisory.md` (only authoritative submission document; v0.3) |
| Runtime-tested | Current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` and tag `3.9.8` (`ecfab591d70a5cb2a56c840c1345961e23fef8a4`) |
| Engagement dir | `/home/teycir/BugBounty/PrefectHQ_prefect/20261216/165423` |
| Report generated | 2026-12-16T17:07:56Z; last amended 2026-12-16T17:11:41Z; v0.2, v0.3, and v0.4 corrections issued 2026-12-16 |
| Historical report | `cve-submission/archive/report_20261216_170756.md` (v0.1, unchanged, not the submission advisory) |
| Historical report SHA-256 | `3f6394ff50bd7b1e642e9735e52f8988e3fd176dc0fb3ecb3255b0604701ccb3` |
| Scope | Local source audit + live loopback SSRF PoCs; no external metadata service contact |
| Status | v0.4 pre-disclosure package; all claims verified in local authorized lab; RT-01 and RT-02 confirmed |
| Disclosure | Private GitHub security advisory submitted to Prefect on 2026-12-16: GHSA-c64x-qf9h-cc7g (not published). VulnCheck CNA case `2cb4e024-7906-4033-9d74-a2da8c0fc86d` submitted for a CVE ID (CVE not yet assigned; reporter handles vendor disclosure). Cover text: `disclosure/drafts/github-security-advisory-v0.4.md`. |

## Disclosure status

**Private report submitted; not public.** On 2026-12-16, the advisory was
submitted to Prefect through GitHub's private security advisory feature:
<https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g>.
The advisory is private and not published. No CVE is assigned yet. A CVE
request was submitted to VulnCheck, the sole selected CNA (reference
`2cb4e024-7906-4033-9d74-a2da8c0fc86d`); the reporter handles vendor
disclosure. The report and PoCs remain private local staging material. See
`disclosure/contact-log.md`.

Do not publish or push this repository publicly until a CVE record is
published (or a vendor fix is released with agreed disclosure). Do not file
with more than one CNA for the same finding.

## Evidence

- `evidence/v0.3-review/default-binding.txt` — `PREFECT_SERVER_API_HOST=127.0.0.1` default and Docker guide external-access note (tag 3.9.8 and main)
- `evidence/v0.3-review/SHA256SUMS.txt` — integrity manifest for v0.3 evidence
- `disclosure/drafts/github-security-advisory-v0.4.md` — submitted disclosure cover text (GHSA-c64x-qf9h-cc7g)
- `evidence/v0.2-version-sweep/runtime-3.9.8/summary.md` — tagged 3.9.8 runtime proof (all four cases)
- `evidence/v0.2-version-sweep/version-matrix.md` — version scope, commits, and source facts
- `evidence/v0.2-version-sweep/duplicate-analysis.md` — public duplicate check and CVE-2026-7724 comparison
- `evidence/v0.2-version-sweep/SHA256SUMS.txt` — integrity manifest for v0.2 evidence
- `evidence/exploit_alibaba_metadata_ip_result.json` — exact `100.100.100.200` SSRF and response-exfiltration result
- `evidence/exploit_cgnat_bypass_result.json` — generic `100.64.0.1` bypass result
- `evidence/exploit_default_allow_private_result.json` — RT-02 default path
- `evidence/exploit_loopback_blocked_control.json` — negative control
- `evidence/validate_restricted_url_full.txt` and `validate_restricted_url_controls.txt` — predicate evidence
- `evidence/listener_hits*.jsonl` and `listener*.log` — listener-side records
- `evidence/create_*.json` / `events_*.json` — captured API/event responses
- `evidence/SHA256SUMS.txt` — integrity manifest for evidence and top-level PoC copies

## License

[MIT License](LICENSE) — Copyright (c) 2026 Teycir
