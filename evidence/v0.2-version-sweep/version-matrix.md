# RT-01 version and source sweep (v0.2)

Captured: 2026-12-16 UTC. Raw source files are in `raw/`; runtime artifacts are in `runtime-3.9.8/`.

## Runtime verification

- Tagged release: `3.9.8`, commit `ecfab591d70a5cb2a56c840c1345961e23fef8a4`.
- PyPI latest stable release at query time: `3.9.8` (uploaded `2026-12-10T23:59:30.734390Z`).
- Wrapper command: `./pocs/reproduce_rt01.sh --source /tmp/opencode/prefect-3.9.8 --port 4297 --outdir /tmp/opencode/rt01-398`.
- Wrapper exit status: `0`; all four cases passed.

| Result file | JSON timestamp (UTC) | Bind host | `allow_private_urls` | Listener hits | Action outcome | Secret in `response_body` |
|---|---|---:|---:|---:|---|---|
| `01-rt01-alibaba-100.100.100.200.json` | 2026-12-16T17:46:11Z | `100.100.100.200` | false | 1 | executed | yes |
| `02-rt01-cgnat-100.64.0.1.json` | 2026-12-16T17:46:16Z | `100.64.0.1` | false | 1 | executed | yes |
| `03-rt02-default-allow-loopback.json` | 2026-12-16T17:46:21Z | `127.0.0.1` | true | 1 | executed | yes |
| `04-control-loopback-blocked.json` | 2026-12-16T17:46:26Z | `127.0.0.1` | false | 0 | failed | no |

The negative control failed with `ValueError` because `127.0.0.1` is a private address. See `runtime-3.9.8/summary.md` and `runtime-3.9.8/wrapper.log`.

## Source inspection

The Webhook block checks `allow_private_urls`, and `validate_restricted_url` rejects only addresses for which `ip.is_private` is true. In 3.6.28.dev2 and later, a connection-time transport check also uses `ip.is_private`.

| Ref | Commit | `Webhook.allow_private_urls` | `validate_restricted_url` uses `ip.is_private` | Connection-time transport check | RT-01 predicate gap present |
|---|---|---|---|---|---|
| `3.0.0` | `c40d069de2d182af586eaf7909ee77beba17fd46` | absent | n/a (Webhook has no such setting) | no | no, via this Webhook path |
| `3.0.1` | `c6b2ffe17e084ff7454e6f2f62fc68df2dcb596d` | absent | n/a (Webhook has no such setting) | no | no, via this Webhook path |
| `3.0.2` | `c846de02f02a5bd01d55b0fa72bfe6cad59d6ccb` | present (L43) | yes (L108) | no | yes |
| `3.6.27` | `bbe32bf9e42cd530661ff63d31a19df16dd98fd7` | present (L46) | yes (L111) | no | yes |
| `3.6.28.dev2` | `6f89b6d66878624ed5e572f85370cb518b630208` | present (L55) | yes (L141, L160) | yes (adds DNS-rebinding transport guard) | yes |
| `3.6.28` | `e4d25f0bafb3b7499c2acafdc06fc7c5f8c67c9d` | present (L55) | yes (L141, L160) | yes | yes |
| `3.9.0` | `1ef3e516d3b3449d19f65b30c45d1e0bff656396` | present (L55) | yes (L141, L160) | yes | yes |
| `3.9.8` | `ecfab591d70a5cb2a56c840c1345961e23fef8a4` | present (L55) | yes (L141, L160) | yes | yes (runtime verified) |
| `3.9.9.dev2` | `d405dd930d6754b3983cc2fdbfd779b2dc6e736b` | present (L55) | yes (L141, L160) | yes | yes |
| `main` | `9b541bce1baf48c1cfb4807a258a740aa813fc12` | present (L55) | yes (L141, L160) | yes | yes (runtime verified) |

Line numbers are from the raw files in `raw/`. The commit for `main` is the public `refs/heads/main` commit observed on 2026-12-16.

## Conclusion

- Runtime-verified affected release: `3.9.8`.
- Source-inspected affected tags: `3.0.2`, `3.6.27`, `3.6.28.dev2`, `3.6.28`, `3.9.0`, `3.9.8`, and `3.9.9.dev2`; current `main` is also affected.
- `3.0.0` and `3.0.1` do not contain the Webhook `allow_private_urls` setting, so this Webhook path does not apply to them.
- Not every intermediate tag was tested. The earliest affected tag observed is `3.0.2`.
- No fixed version was observed.
- The 3.6.28.dev2 change that fixes CVE-2026-7724 adds connection-time validation, but keeps the same `ip.is_private` predicate. It does not close RT-01.
