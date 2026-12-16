# Advisory — prefect: Webhook SSRF hardening bypass via RFC 6598 CGNAT addresses (RT-01)

> **SUBMITTED privately — not public.** Submitted to Prefect through GitHub's private security advisory feature on 2026-12-16 as **GHSA-c64x-qf9h-cc7g** (<https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g>). No CVE is assigned and no CNA submission has been sent. Do not publish this advisory publicly before a CVE record is published or a vendor fix is released with agreed disclosure. Do not open a public issue.
>
> **Authoritative submission document:** This file is the only authoritative submission advisory. Supporting documents are `errata-20261216.md`, `attack-path-simple.md`, `attacker-cost.md`, `range-verification.txt`, and `MANIFEST.txt`. The historical v0.1 report at `archive/report_20261216_170756.md` is kept for provenance only; do not use it as the submission advisory.
>
> **v0.3 pre-disclosure review (2026-12-16):** default API binding clarified, affected-version wording tightened, privilege prerequisite added, CVSS rationale expanded, remediation tests specified, and the archived report separated from submission documents. No vendor contact has been sent.
>
> **v0.4 pre-disclosure cleanup (2026-12-16):** fixed the PoC pinned-version label, added the RFC 6598 security-contract and restricted-address semantics section, removed live-metadata reproduction wording, and regenerated pinned hashes.
>
> **v0.5 submission record (2026-12-16):** submitted privately to PrefectHQ/prefect as GHSA-c64x-qf9h-cc7g. The advisory is private and not published. No CVE is assigned; no CNA submission has been sent. See `../disclosure/contact-log.md`.

## Metadata

| Field | Value |
|---|---|
| Package | `prefect` |
| Repository | `https://github.com/PrefectHQ/prefect` |
| Affected versions | Observed affected versions include `3.0.2`, `3.6.27`, `3.6.28.dev2`, `3.6.28`, `3.9.0`, and `3.9.8`. Additional source-inspected affected versions: `3.9.9.dev2` and current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`. Runtime-confirmed on tagged `3.9.8` (commit `ecfab591d70a5cb2a56c840c1345961e23fef8a4`) and current `main`. Tags `3.0.0` and `3.0.1` lack the Webhook `allow_private_urls` setting. Not every intermediate release was checked. |
| Patched versions | none recorded |
| Severity | High (RT-01); Informational (RT-02) |
| CVSS 3.1 (proposed primary) | **8.6** — `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N` — unauthenticated, network-reachable self-hosted deployment with `PREFECT_SERVER_API_AUTH_STRING` unset. The API must be exposed by the operator; the default bind is `127.0.0.1`. |
| Alternate score (limited external auth) | **7.7** — `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N` — an external auth layer limits the attacker to a principal that can create blocks and automations |
| Alternate score (shared admin credential needed) | **6.8** — `CVSS:3.1/AV:N/AC:L/PR:H/UI:N/S:C/C:H/I:N/A:N` — attacker must obtain the single shared built-in Basic Auth credential |
| CWE | CWE-918 (Server-Side Request Forgery); RT-02 also CWE-1188 |
| Privilege prerequisite | The attacker must be able to create Webhook block documents and automations and read the resulting automation action events. |
| Reporter / credit | Teycir (`https://github.com/Teycir`) |
| CVE | none assigned or recorded |
| Related CVE | CVE-2026-7724 / GHSA-p3pq-hxmr-vqqr — related DNS-rebinding issue; not a duplicate |
| Disclosure | private advisory submitted to vendor on 2026-12-16: GHSA-c64x-qf9h-cc7g (not published); no CNA selected; no fixed deadline |
| GHSA (private) | GHSA-c64x-qf9h-cc7g — <https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g> |

## Summary

Prefect Webhook blocks support an `allow_private_urls` setting intended to prevent server-side requests to private or internal destinations when set to `false`. Pre-flight URL validation in `src/prefect/utilities/urls.py` and, in newer versions, connection-time `SSRFProtectedAsyncHTTPTransport` validation reject addresses only when Python's `ipaddress` module reports `ip.is_private == True`.

On Python 3.12, the RFC 6598 Shared Address Space `100.64.0.0/10` reports `is_private=False` and `is_global=False`. URLs in that range therefore pass validation with `allow_private_urls=false`. The range includes the Alibaba Cloud ECS metadata service address `100.100.100.200` and Tailscale/internal addresses. The attacker must be able to create Webhook block documents and automations and read the resulting automation action events.

The `call-webhook` automation action records the HTTP response in the resulting event as `response_body: truncated_to(1000, response.text)`. A principal able to read `/api/events/filter` can retrieve that response body. The result is server-side request forgery with response exfiltration, bypassing the explicit hardening setting.

Separately, the Webhook block's default `allow_private_urls=true` (RT-02) permits loopback SSRF and the same response-exfiltration path. This is recorded as an informational hardening gap, not as the primary vulnerability.

## Attack prerequisites

**Privilege prerequisite:** The attacker must be able to create Webhook block documents and automations and read the resulting automation action events.

- **API reachability:** Prefect's `PREFECT_SERVER_API_HOST` setting defaults to `127.0.0.1`. A default local server is therefore not directly reachable from another host. A remote attacker needs the operator to expose the API, for example with `--host 0.0.0.0`, a reverse proxy, or container port publishing. The recorded lab server was bound to `127.0.0.1`; the reproduction proves the server-side request path, not remote exposure of the API. The primary 8.6 score assumes a network-reachable API.
- **Authentication:** With `PREFECT_SERVER_API_AUTH_STRING` unset, the API requires no credentials. The built-in Basic Auth option uses one shared credential; there is no per-user RBAC in the reviewed self-hosted API path. A lower-privileged identity applies only behind an external auth proxy or custom layer.
- **Destination reachability:** The Prefect server must be able to reach the target address in `100.64.0.0/10`. Network egress controls can block it.

## Details

- `src/prefect/utilities/urls.py` (line numbers for tag 3.9.8; same predicate on current `main`):
  - `validate_restricted_url` L74; literal IP check `if ip.is_private` L141; resolved-hostname check `if ip.is_private` L160.
  - `_resolve_and_validate_for_connect` and `SSRFProtectedAsyncHTTPTransport` repeat the same `ip.is_private` predicate at connection time.
- `src/prefect/blocks/webhook.py`:
  - `allow_private_urls` default `True` L55–L58.
  - pre-flight `validate_restricted_url(...)` call when false L80–L81.
- `src/prefect/server/events/actions.py`:
  - `CallWebhook.act` records the response.
  - response body copied as `response_body: truncated_to(1000, response.text)`.
- `tests/utilities/test_urls.py`:
  - restricted URL cases cover RFC1918, loopback, link-local, and similar cases but omit `100.64.0.0/10`.

Observed affected versions include `3.0.2`, `3.6.27`, `3.6.28.dev2`, `3.6.28`, `3.9.0`, and `3.9.8`; additional source-inspected versions `3.9.9.dev2` and current `main` are also affected. Tags `3.0.2` and `3.6.27` call `validate_restricted_url` when `allow_private_urls=false`, but have no connection-time SSRF transport guard. The pre-flight `is_private` predicate still accepts RFC 6598. CVE-2026-7724 fixed a separate DNS-rebinding TOCTOU issue in `3.6.28.dev2` by adding connection-time validation, but kept the same predicate.

The root cause is the use of `ip.is_private` instead of a predicate that rejects non-global/reserved ranges, including explicit coverage for RFC 6598. The same omission exists in both validation paths.

## Security contract and restricted-address semantics

The control is an SSRF protection, not only a check for RFC1918 space.

- The Webhook field is named `allow_private_urls`; its field description is "Whether to allow notifications to private URLs. Defaults to True." (`src/prefect/blocks/webhook.py` L55–L58).
- `validate_restricted_url`'s own docstring states: "Validate that the provided URL is safe for outbound requests. This prevents attacks like SSRF (Server Side Request Forgery), where an attacker can make requests to internal services (like the GCP metadata service, localhost addresses, or in-cluster Kubernetes services)." (`src/prefect/utilities/urls.py` L74–L79).
- RFC 6598 designates `100.64.0.0/10` as Shared Address Space. It is not globally reachable in the ordinary public Internet routing model, and it is used for internal service connectivity. Carrier-grade NAT, Tailscale, and the Alibaba Cloud ECS metadata address `100.100.100.200` are examples.
- For this report, a "restricted address" means a non-global or special-purpose destination that is not reachable on the ordinary public Internet, including RFC1918, loopback, link-local, RFC 6598 Shared Address Space, IPv6 ULA/link-local, and IPv4-mapped IPv6 forms. The setting name uses "private" as shorthand for this class. The implementation checks only `ip.is_private`, which does not cover the whole class.
- Python's `ip.is_private` is an implementation detail, not the security boundary. It returns `False` for RFC 6598 even though `is_global` is also `False`. Treating "not `is_private`" as "safe to contact" lets the server reach shared/internal destinations that an operator using `allow_private_urls=false` reasonably expects the SSRF protection to exclude.
- The same omission is present in the pre-flight and connection-time checks, so the DNS-rebinding hardening added for CVE-2026-7724 does not close it.

If the maintainers interpret `allow_private_urls` more narrowly (for example, only RFC1918, loopback, and link-local addresses), the wording is narrower than the SSRF purpose stated in the function docstring. That interpretation question is for the vendor to confirm during private disclosure. Under the documented SSRF purpose, RFC 6598 Shared Address Space is a restricted, non-global destination that the control should reject.

## Duplicate analysis

Public searches on 2026-12-16 found no matching GitHub issue, PR, advisory, or CVE for the RFC 6598 predicate bypass. Public searches cannot prove that no private report exists. Full queries and comparison: `../evidence/v0.2-version-sweep/duplicate-analysis.md`.

`CVE-2026-7724` / `GHSA-p3pq-hxmr-vqqr` is not a duplicate. It is a DNS-rebinding TOCTOU issue (CWE-362/CWE-367) fixed by commit `7c70ac54a5e101431d83b9f2681ec88d5e0021ed` in `3.6.28.dev2`. RT-01 needs no DNS: literal IP URLs pass validation. The CVE-2026-7724 fix does not add RFC 6598 coverage, and runtime testing on 3.9.8 confirms RT-01 remains after that fix.

## Proof of concept

### One-command reproduction (recommended for triage)

From the repository root:

```bash
./pocs/reproduce_rt01.sh --source /path/to/prefect --outdir /tmp/rt01-repro
```

The wrapper starts an isolated unauthenticated Prefect server from the source checkout, adds `100.100.100.200/32` and `100.64.0.1/32` to loopback for the run, runs the RT-01 pair with `allow_private_urls=false`, runs the default-loopback RT-02 path, and runs the blocked-loopback negative control. It then removes the server and only the aliases it added, and writes the four JSON results plus the server log and database under `--outdir`.

With default options, it exits zero only when all four assertions pass: RT-01 listener hit with action executed and the secret present in `response_body` for both `100.100.100.200` and `100.64.0.1`; RT-02 executed for `127.0.0.1` with the default `allow_private_urls=true`; and the negative control failed with zero listener hits despite the listener being active.

Expected tail:

```text
[PASS] 01-rt01-alibaba-100.100.100.200
[PASS] 02-rt01-cgnat-100.64.0.1
[PASS] 03-rt02-default-allow-loopback
[PASS] 04-control-loopback-blocked
RESULT: PASS — end-to-end RT-01 reproduced
```

Prerequisites: Linux, Python (3.12 used for the recorded evidence), and either root, pre-existing loopback aliases, or Docker for the temporary aliases (the wrapper uses a one-shot `--cap-add NET_ADMIN` helper when not root). No external metadata service is contacted.

Verified end-to-end on 2026-12-16:

- Current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` from the sibling `prefect-audit` checkout, 17:27:26Z–17:27:55Z.
- Tagged release `3.9.8` (commit `ecfab591d70a5cb2a56c840c1345961e23fef8a4`), 17:46:11Z–17:46:26Z, exit 0. Evidence: `../evidence/v0.2-version-sweep/runtime-3.9.8/`.

The recorded server was bound to `127.0.0.1`. The run proves the SSRF chain inside the server, not remote access to the API.

If `--source` is omitted, the wrapper uses a sibling `../prefect-audit` checkout when present, otherwise shallow-clones commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`.

### Tagged 3.9.8 verification

```text
[PASS] 01-rt01-alibaba-100.100.100.200
       listener_hits=1 client=100.100.100.200 action=executed response_body='{"secret": "PREFECT_SSRF_PROOF_...", ...}'
[PASS] 02-rt01-cgnat-100.64.0.1
       listener_hits=1 client=100.64.0.1 action=executed response_body='{"secret": "PREFECT_SSRF_PROOF_...", ...}'
[PASS] 03-rt02-default-allow-loopback
       listener_hits=1 client=127.0.0.1 action=executed response_body='{"secret": "PREFECT_SSRF_PROOF_...", ...}'
[PASS] 04-control-loopback-blocked
       listener_hits=0 client=- action=failed response_body=''
RESULT: PASS — end-to-end RT-01 reproduced
```

### Manual steps

Prerequisites: a Prefect source checkout at commit `9b541bce1baf48c1cfb4807a258a740aa813fc12` or tag `3.9.8`, Python 3.12, and a local self-hosted Prefect server. These manual steps are lab-only. Add `100.100.100.200/32` and `100.64.0.1/32` to loopback for the run. Do not test against or contact a real cloud metadata service.

1. Install the checkout and start an isolated server:

```bash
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

2. Emulate the metadata and CGNAT addresses on loopback:

```bash
docker run --rm --net=host --cap-add NET_ADMIN alpine:3.20 sh -c \
  'ip addr add 100.100.100.200/32 dev lo; ip addr add 100.64.0.1/32 dev lo'
```

3. Run the self-contained exploit from the pack. It starts its listener, creates the Webhook block (`allow_private_urls=false`) and the event-triggered `call-webhook` automation, posts the trigger event, and reads the resulting action event:

```bash
PACK=/home/teycir/Repos/prefect-cve
AUDIT=/home/teycir/Repos/prefect-audit
cd "$PACK"

"$AUDIT/.venv/bin/python" pocs/exploit_ssrf.py \
  --prefect-url http://127.0.0.1:4200/api \
  --bind-host 100.100.100.200 \
  --allow-private-urls false \
  --expect executed

"$AUDIT/.venv/bin/python" pocs/exploit_ssrf.py \
  --bind-host 100.64.0.1 --allow-private-urls false --expect executed
```

4. Run the negative control; loopback with hardening enabled must fail and must not reach the listener:

```bash
"$AUDIT/.venv/bin/python" pocs/exploit_ssrf.py \
  --bind-host 127.0.0.1 --allow-private-urls false --expect blocked
```

5. Clean up the lab addresses and stop the server:

```bash
docker run --rm --net=host --cap-add NET_ADMIN alpine:3.20 sh -c \
  'ip addr del 100.100.100.200/32 dev lo 2>/dev/null || true; \
   ip addr del 100.64.0.1/32 dev lo 2>/dev/null || true'
```

Observed on the tested revisions (current `main` and tag `3.9.8`):

- `validate_restricted_url` rejected `127.0.0.1` and `169.254.169.254`, but accepted `100.64.0.1`, `100.100.100.200`, and `100.127.255.254`.
- With `allow_private_urls=false`, the listener received requests from `100.100.100.200` and `100.64.0.1`; the `prefect.automation.action.executed` event included `status_code: 200` and `response_body` containing the listener secret.
- With `allow_private_urls=false`, `127.0.0.1` produced `prefect.automation.action.failed` with a `ValueError` for the private address and zero listener hits.
- With the documented default `allow_private_urls=true`, `127.0.0.1` reached the listener and the secret was returned in the action event (RT-02).

Evidence from the original current-`main` run is archived under `evidence/`; see `evidence/exploit_alibaba_metadata_ip_result.json`, `evidence/exploit_cgnat_bypass_result.json`, `evidence/exploit_default_allow_private_result.json`, `evidence/exploit_loopback_blocked_control.json`, and `evidence/validate_restricted_url_full.txt`. Evidence from the 3.9.8 run is under `evidence/v0.2-version-sweep/runtime-3.9.8/`.

## Impact

| Impact | Status |
|---|---|
| SSRF to RFC 6598 addresses with `allow_private_urls=false` | Confirmed on current `main` and 3.9.8 |
| Request to Alibaba Cloud metadata IP `100.100.100.200` | Confirmed with a loopback emulation of that address |
| Response body disclosure through `prefect.automation.action.executed` | Confirmed (up to 1,000 characters) |
| Real Alibaba Cloud ECS instance-role credential retrieval | Not tested; conditional escalation |
| Loopback SSRF under default `allow_private_urls=true` | Confirmed (RT-02, informational) |
| Remote code execution or filesystem access | Not demonstrated |

The attacker must be able to create Webhook block documents and automations and read the resulting automation action events. In a network-reachable self-hosted deployment with no API auth string configured, any client that can reach the API and has those permissions can create the block and automation. The default `PREFECT_SERVER_API_HOST` is `127.0.0.1`; remote exposure requires operator configuration such as `--host 0.0.0.0`, a reverse proxy, or port publishing.

With the built-in Basic Auth setting enabled, the operator configures one shared `admin:pass`-style credential (`PREFECT_SERVER_API_AUTH_STRING`); no per-user RBAC was found in the reviewed self-hosted API path. An attacker who needs that shared credential gets 6.8 (`PR:H`). A lower-privileged identity applies only when an external auth proxy or custom layer provides it, giving 7.7 (`PR:L`).

Real metadata credential retrieval was not tested. It depends on the target metadata service accepting the request without extra headers or a token and on the useful response fitting within the 1,000-character `response_body` limit. The primary control bypass is specifically relevant to deployments that rely on `allow_private_urls=false` as an SSRF defense.

### CVSS rationale

The primary vector is proposed as **8.6 High**, not as an unconditional severity rating:

- `AV:N` assumes the operator exposed the API over a network. The default bind is `127.0.0.1`; a loopback-only API would not have `AV:N`.
- `PR:N` applies only when `PREFECT_SERVER_API_AUTH_STRING` is unset in a network-reachable deployment.
- `S:C` reflects that the Prefect server can act on a separate internal service and return its response through the automation event.
- `C:H` is justified by the potential disclosure of sensitive internal service responses reachable from the Prefect server, not by a claim of actual Alibaba Cloud credential theft. The response body is limited to 1,000 characters per action, but an attacker can make multiple requests and internal responses can contain secrets or sensitive data within that limit. The real-data impact depends on which internal services are reachable and what they return. The vendor or CNA may adjust `C:H` for a specific deployment.
- `I:N` and `A:N` because no integrity or availability impact was demonstrated.

The alternate vectors use the same assumptions with `PR:L` for an external low-privilege identity and `PR:H` for the shared built-in credential.

## Affected deployments

Self-hosted Prefect server/API deployments that expose the API to users or API principals who can create Webhook block documents and automations, especially where `allow_private_urls=false` is used as a security control. Remote exposure is not the default because the API binds to `127.0.0.1`; deployments that expose the API with no auth string, or that provide lower-privilege external identities, match the proposed score scenarios. Deployments on networks where `100.100.100.200` or other `100.64.0.0/10` services are reachable may be exposed. Prefect Cloud was not tested. Deployments with default `allow_private_urls=true` also permit loopback SSRF (RT-02).

## Remediation

1. Use one shared restricted-address policy in both `validate_restricted_url` and the connection-time transport validation. Do not use `ip.is_private` as the sole predicate. Reject every non-global or special-purpose destination, including RFC 6598 `100.64.0.0/10`, loopback, link-local, RFC1918, IPv6 ULA, IPv4-mapped IPv6, and other reserved ranges.
2. Add regression tests for both the pre-flight and connection-time paths. Do not rely only on one Boolean property such as `is_global`. At minimum cover:
   - RFC1918: `10.0.0.1`, `172.16.0.1`, `192.168.1.1`.
   - RFC 6598: `100.64.0.1`, `100.100.100.200`, `100.127.255.254`, and boundary addresses.
   - Loopback: `127.0.0.1` and `::1`.
   - Link-local: `169.254.169.254` and `fe80::1`.
   - IPv6 ULA: `fd00::1`.
   - IPv4-mapped IPv6: `::ffff:127.0.0.1` and `::ffff:100.64.0.1`.
   - DNS resolution to a restricted address, including a hostname that resolves to both public and restricted addresses.
3. Defense in depth: restrict API access to block-document and automation creation; block server egress to metadata endpoints and `100.64.0.0/10` where not needed; limit or redact `response_body` in automation action events.
4. Consider changing the default `allow_private_urls` to `false` or requiring explicit opt-in (RT-02; prior public PR #22168 proposed this and was closed unmerged).

## References

- CWE-918: https://cwe.mitre.org/data/definitions/918.html
- CWE-1188: https://cwe.mitre.org/data/definitions/1188.html
- CVSS calculator: https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N
- RFC 6598 (Shared Address Space): https://www.rfc-editor.org/rfc/rfc6598
- CVE-2026-7724 / GHSA-p3pq-hxmr-vqqr: https://github.com/advisories/GHSA-p3pq-hxmr-vqqr
- Version sweep: `../evidence/v0.2-version-sweep/version-matrix.md`
- Default-binding evidence: `../evidence/v0.3-review/default-binding.txt`
- Duplicate analysis: `../evidence/v0.2-version-sweep/duplicate-analysis.md`
- Errata: `errata-20261216.md`
- Historical v0.1 report (not the submission advisory): `archive/report_20261216_170756.md`

## Attribution

Credit for this finding: Teycir (`https://github.com/Teycir`). If a CVE is assigned, include the reporter in the credit field.
