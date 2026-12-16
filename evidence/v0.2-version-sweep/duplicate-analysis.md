# RT-01 duplicate analysis (v0.2)

Checked: 2026-12-16T17:53Z. This is a public-source check, not proof that no private report exists.

## Queries and results

GitHub issue/PR search API, `repo:PrefectHQ/prefect`:

| Query | Total results | Relevant match |
|---|---:|---|
| `"100.64.0.0/10"` | 0 | none |
| `"100.64.0.1"` | 0 | none |
| `CGNAT` | 0 | none |
| `"RFC 6598"` | 1 | PR #6598, unrelated to the IP range |
| `SSRF in:title,body` | 14 | no CGNAT predicate bypass found in reviewed titles |

Local repository check:

- Only one prior Prefect report exists in the local archive.
- A prior report for another product used the same RFC 6598 predicate gap. That is technique overlap, not a Prefect duplicate.

## Comparison with CVE-2026-7724

| Field | CVE-2026-7724 | RT-01 |
|---|---|---|
| Advisory | `GHSA-p3pq-hxmr-vqqr` (OSV alias `PYSEC-2026-2959`) | Not assigned |
| Title | Prefect SSRF Bypass via DNS Rebinding in `validate_restricted_url` | Webhook SSRF hardening bypass via RFC 6598 CGNAT addresses |
| Published | 2026-05-04T03:31:28Z | Private draft |
| Root cause | DNS-rebinding time-of-check/time-of-use gap between URL validation and connection | `ip.is_private` predicate omits RFC 6598 `100.64.0.0/10`, which is `is_private=False` and `is_global=False` |
| CWE | CWE-362, CWE-367 | CWE-918 |
| Affected range in advisory | `< 3.6.28.dev2` | Observed in 3.0.2 through 3.9.8 and current main |
| Fix | Commit `7c70ac54a5e101431d83b9f2681ec88d5e0021ed`, release `3.6.28.dev2` | None recorded |
| DNS required | Yes, for the TOCTOU path | No; literal IP URLs pass validation |
| Still present after the CVE-2026-7724 fix | n/a | Yes; 3.6.28.dev2 and later add connection-time validation but keep the same `ip.is_private` predicate |

## Conclusion

CVE-2026-7724 is related because it touches the same validation function. It is not a duplicate. The fix for CVE-2026-7724 adds connection-time validation but does not add RFC 6598 coverage. Runtime checks on Prefect 3.9.8 confirm RT-01 remains present after that fix.

References:

- https://github.com/advisories/GHSA-p3pq-hxmr-vqqr
- https://nvd.nist.gov/vuln/detail/CVE-2026-7724
- https://github.com/PrefectHQ/prefect/pull/21591
- https://github.com/PrefectHQ/prefect/commit/7c70ac54a5e101431d83b9f2681ec88d5e0021ed
- Local raw source: `raw/3.6.28.dev2__src_prefect_utilities_urls.py`
