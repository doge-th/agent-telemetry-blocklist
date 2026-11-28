# What goes in this repository

A curated, **evidence-backed** list of telemetry / data-collection endpoints
used by AI coding agents and assistant clients, plus ready-to-use blocking
rules. The rule formats are commodity; the value here is the per-endpoint
metadata: what is actually sent, whether user content is included, whether
an in-app switch exists, and where the evidence lives in the shipped client.

## Entry schema (`apps/<app>.yaml`)

| field | required | meaning |
|---|---|---|
| `app` | yes | short id, matches the filename |
| `vendor` | yes | company behind the product |
| `platforms` | yes | where the client ships |
| `product_url` | no | official page or repo |
| `note` | no | scope of the review that produced this entry (build, region, method) |
| `endpoints[]` | yes | one per remote sink (see below) |
| `settings[]` | no | in-app switches that stop collection, with their defaults |

### `endpoints[]` fields

| field | meaning |
|---|---|
| `domain` | host, or `host/path` when only part of the host is the sink |
| `purpose` | what the sink is for |
| `sends` | concrete fields/payload, factually stated |
| `user_content` | does user-authored text (prompts, files, queries) reach it |
| `switch` | in-app switch that stops it, or `none` |
| `blockable` | `true` only if rejecting this **domain** does not break product function |
| `blockable_note` | required when `blockable: false` (usually: shares the product API host) |
| `evidence` | where in the shipped client the send path lives (paths/identifiers, no code dumps) |
| `verified` / `client_version` | date checked and build checked |

## Hard rules for contributions

1. **Facts only.** Write "sends X to Y", never "steals / spies / violates the law". The evidence speaks for itself.
2. **Evidence required.** Every endpoint needs an `evidence` field a reviewer could check: code paths you read, config keys, or a captured request (with tokens redacted). "I saw it in my firewall" is not enough.
3. **No proprietary artifacts.** Never commit unpacked application code, patched installers, or any file extracted from an app bundle. Describe, don't republish.
4. **No credentials, no account ids, no captured payloads with personal data.**
5. **`verified` dates are metadata, mandatory.** Entries rot; say when you checked and against which build.
6. **Blockable ≠ harmful.** Mark `blockable: false` honestly when a domain also serves the product. Offer the switch as the mitigation.
