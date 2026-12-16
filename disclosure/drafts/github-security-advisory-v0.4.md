# GitHub private security advisory draft — RT-01 (v0.4)

**Status: SUBMITTED PRIVATELY on 2026-12-16 as GHSA-c64x-qf9h-cc7g.** Reference: <https://github.com/PrefectHQ/prefect/security/advisories/GHSA-c64x-qf9h-cc7g>. The advisory is private and not published. Do not open a public issue.

## Title

Webhook SSRF hardening bypass via RFC 6598 CGNAT addresses with response exfiltration

## Summary

Prefect Webhook blocks with `allow_private_urls=false` reject only addresses for which Python reports `ip.is_private == True`. Python 3.12 reports the RFC 6598 Shared Address Space `100.64.0.0/10` as `is_private=False` and `is_global=False`. URLs in that range, including `100.100.100.200` and `100.64.0.1`, therefore pass validation even when the hardening setting is enabled.

The `call-webhook` automation action returns up to 1,000 characters of the HTTP response as `response_body` in the `prefect.automation.action.executed` event. A principal that can create Webhook block documents and automations and read the resulting automation action events can turn the SSRF into response disclosure.

## Security contract and restricted-address semantics

The setting is an SSRF control, not only a check for RFC1918 space:

- The field is named `allow_private_urls`; its description is "Whether to allow notifications to private URLs. Defaults to True."
- `validate_restricted_url`'s docstring says it prevents SSRF "where an attacker can make requests to internal services (like the GCP metadata service, localhost addresses, or in-cluster Kubernetes services)."
- RFC 6598 designates `100.64.0.0/10` as Shared Address Space. It is not globally reachable on the ordinary public Internet and is used for internal connectivity such as carrier-grade NAT, Tailscale, and the Alibaba Cloud ECS metadata address `100.100.100.200`.
- A restricted address here means a non-global or special-purpose destination, including RFC1918, loopback, link-local, RFC 6598, IPv6 ULA/link-local, and IPv4-mapped IPv6. The setting name uses "private" as shorthand. The code checks only `ip.is_private`, which does not cover the whole class.
- The same omission exists in pre-flight and connection-time validation, so the CVE-2026-7724 DNS-rebinding fix does not close it.

If the maintainers intend `allow_private_urls` to cover a narrower set, that is the intended-boundary question for private disclosure. Under the documented SSRF purpose, RFC 6598 is a restricted, non-global destination that the control should reject.

## Affected versions

Observed affected versions include `3.0.2`, `3.6.27`, `3.6.28.dev2`, `3.6.28`, `3.9.0`, and `3.9.8`. Additional source-inspected affected versions: `3.9.9.dev2` and current `main` commit `9b541bce1baf48c1cfb4807a258a740aa813fc12`. Runtime-confirmed on tagged `3.9.8` and current `main`. No fixed version was observed. Not every intermediate release was checked.

## Attack prerequisites

The attacker must be able to create Webhook block documents and automations and read the resulting automation action events.

The API must be reachable by the attacker. `PREFECT_SERVER_API_HOST` defaults to `127.0.0.1`; a remote attack requires the operator to expose the API (for example `--host 0.0.0.0`, a reverse proxy, or port publishing). With `PREFECT_SERVER_API_AUTH_STRING` unset, the API is unauthenticated. Built-in Basic Auth is one shared credential; no per-user RBAC was found in the reviewed self-hosted API path.

## Evidence

- Tagged `3.9.8` runtime run: `100.100.100.200` and `100.64.0.1` succeed with `allow_private_urls=false`; `127.0.0.1` is rejected with the setting enabled; the documented `allow_private_urls=true` default permits loopback.
- The exact Alibaba Cloud metadata address was emulated on loopback. No external metadata service was contacted. Real instance-role credential retrieval was not tested.
- The draft advisory and supporting evidence are in `../../cve-submission/advisory.md`, `../../evidence/v0.2-version-sweep/`, and `../../evidence/v0.3-review/default-binding.txt`.

## Suggested remediation

Use one shared restricted-address policy in pre-flight and connection-time validation. Do not rely on `ip.is_private` alone. Reject RFC 6598 and other non-global or special-purpose ranges. Add tests for RFC1918, RFC 6598, loopback, link-local, IPv6 ULA, IPv6 link-local, IPv4-mapped IPv6, and DNS resolution to restricted addresses. Apply the policy in both validation paths.

## Disclosure status

No CVE is assigned. The private vendor report was submitted on 2026-12-16; no CNA submission has been sent. The advisory is private and not published.
