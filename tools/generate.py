#!/usr/bin/env python3
"""Generate ready-to-use blocking rules from apps/*.yaml.

Outputs (in dist/):
  hosts.txt      — /etc/hosts style (0.0.0.0 <domain>)
  clash.yaml     — Clash / mihomo rule-provider payload (classical: DOMAIN,<host>)
  surge.list     — Surge / Loon / Stash rule list (DOMAIN,<host>,REJECT)
  sing-box.json  — sing-box route rule { "domain": [...] }

Only endpoints with `blockable: true` and `opt_in` absent are emitted.
Opt-in endpoints (e.g. update servers, which some users deliberately block)
are listed in dist/optional.txt with their trade-off. Endpoints that share
the product API host are never emitted; they carry a switch instead.

Usage: generate.py [apps_dir] [out_dir]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
APPS_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "apps"
OUT_DIR = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "dist"

HEADER = (
    "AI agent telemetry blocklist — generated from apps/*.yaml. Do not edit by hand.\n"
    "Facts and evidence per endpoint live in the repository; blocking covers transmission,\n"
    "not local collection. See the repo README for method and caveats."
)


def commented(header: str, prefix: str) -> str:
    return "\n".join(prefix + " " + line for line in header.splitlines())


def main() -> None:
    default: list[tuple[str, str, str]] = []
    opt_in: list[tuple[str, str, str]] = []
    for entry_file in sorted(APPS_DIR.glob("*.yaml")):
        data = yaml.safe_load(entry_file.read_text(encoding="utf-8"))
        app = data["app"]
        for ep in data.get("endpoints", []):
            if not ep.get("blockable"):
                continue
            domain = ep["domain"]
            if "/" in domain:  # path-scoped entry cannot be domain-blocked
                continue
            item = (domain, app, ep.get("purpose", ""))
            (opt_in if ep.get("opt_in") else default).append(item)

    if not default:
        sys.exit("no blockable endpoints found")

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    hosts = [commented(HEADER, "#"), "#"]
    hosts += [f"0.0.0.0 {d}" for d, _, _ in default]
    (OUT_DIR / "hosts.txt").write_text("\n".join(hosts) + "\n", encoding="utf-8")

    clash = [commented(HEADER, "#"), "payload:"]
    clash += [f"  - DOMAIN,{d}" for d, _, _ in default]
    (OUT_DIR / "clash.yaml").write_text("\n".join(clash) + "\n", encoding="utf-8")

    surge = [commented(HEADER, "#")]
    surge += [f"DOMAIN,{d},REJECT" for d, _, _ in default]
    (OUT_DIR / "surge.list").write_text("\n".join(surge) + "\n", encoding="utf-8")

    singbox = {"_comment": HEADER, "version": 1, "rules": [{"domain": [d for d, _, _ in default]}]}
    (OUT_DIR / "sing-box.json").write_text(json.dumps(singbox, indent=2) + "\n", encoding="utf-8")

    optional = [commented(HEADER, "#"), "#", "# Opt-in endpoints: blocking these has a functional trade-off.", "#"]
    for d, app, purpose in opt_in:
        optional.append(f"# {d}  [{app}]  {purpose}")
    optional += [f"# 0.0.0.0 {d}" for d, _, _ in opt_in]
    (OUT_DIR / "optional.txt").write_text("\n".join(optional) + "\n", encoding="utf-8")

    for d, _, purpose in default:
        print(f"  {d:34s} {purpose[:66]}")
    for d, _, purpose in opt_in:
        print(f"  {d:34s} [opt-in] {purpose[:56]}")


if __name__ == "__main__":
    main()
