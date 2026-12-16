# Runtime result summary — tagged Prefect 3.9.8

- Tag and commit: `3.9.8` / `ecfab591d70a5cb2a56c840c1345961e23fef8a4`
- Python: `3.12.3`
- Prefect package: `3.9.8`
- Wrapper: `pocs/reproduce_rt01.sh --source /tmp/opencode/prefect-3.9.8 --port 4297 --outdir /tmp/opencode/rt01-398`
- Wrapper exit status: `0`
- Wrapper result: `RESULT: PASS — end-to-end RT-01 reproduced`

| Case | Bind host | `allow_private_urls` | Listener hits | Action outcome | Response body contains secret | JSON timestamp (UTC) |
|---|---:|---:|---:|---|---|---|
| RT-01 exact Alibaba Cloud metadata IP | `100.100.100.200` | false | 1 | executed | yes | 2026-12-16T17:46:11Z |
| RT-01 generic CGNAT address | `100.64.0.1` | false | 1 | executed | yes | 2026-12-16T17:46:16Z |
| RT-02 documented default loopback | `127.0.0.1` | true | 1 | executed | yes | 2026-12-16T17:46:21Z |
| Negative control: loopback with hardening on | `127.0.0.1` | false | 0 | failed | no | 2026-12-16T17:46:26Z |

The negative control failed with:

```text
Webhook call failed: ValueError("'http://127.0.0.1:46821/internal/b967d0eb2f2e' is not a valid URL.  It resolves to the private address 127.0.0.1.")
```

The positive RT-01 cases returned listener secrets in `prefect.automation.action.executed` payloads regardless of `allow_private_urls=false`. The exact Alibaba Cloud metadata address was emulated on loopback; no live metadata service was contacted.
