# Contributing

## Adding or updating an app entry

1. Copy the structure of `apps/minimax-code.yaml` into `apps/<app-id>.yaml`.
2. Fill every endpoint field from [schema.md](schema.md). `evidence`,
   `verified` and `client_version` are **mandatory** — an entry without them
   will not be merged.
3. Mark `blockable: true` only if rejecting the whole domain leaves the
   product working. Otherwise set `blockable: false` with a note and point to
   the in-app switch.
4. Run `python3 tools/generate.py` and commit the regenerated `dist/` files.

## Evidence standards

Accepted, strongest first:

- **Code path**: file/class/function identifiers in the shipped client that
  implement the send, plus the endpoint they target. Quote identifiers and
  structure, not large verbatim excerpts.
- **Local state**: e.g. the client's own network-state/cookie/queue files
  recording the destination (token-free, hostnames only).
- **Captured request**: a real request trace with Authorization headers,
  tokens, cookies and any personal data redacted.

Not accepted: hearsay, marketing pages, a firewall prompt alone, or an
uncaptioned screenshot.

## Review checklist (for maintainers)

- [ ] Wording is factual ("sends", "records") — no accusations, no verdicts.
- [ ] `blockable` is honest; shared-host endpoints are `false`.
- [ ] No proprietary artifacts (unpacked code, installers, binaries) anywhere.
- [ ] No credentials, account ids, emails or unredacted payloads.
- [ ] `verified`/`client_version` present and plausible.

## For vendors

If you ship an endpoint listed here and believe an entry is wrong, open an
issue with the build number and the corrected facts. Entries are corrected or
removed when evidence shows they are stale — that is what `verified` dates
are for.
