#!/usr/bin/env python3
"""Validate the public duplicate-authority register (ORG-AUTH).

The register at ``specs/crossrepo-authority-governance/authority-register.json``
is a governance index of public architecture decisions. It holds public
GitHub resources only; owner repositories keep their own design and test
contracts. This validator reads the committed file and reports one finding per
violation. It never contacts the network.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path
from typing import Any

#: The documented decision states, in lifecycle order.
DECISION_STATES = ("PROPOSED", "DECIDED", "MIGRATING", "CLOSED")
#: The documented receipt kinds.
RECEIPT_KINDS = ("implementation", "test", "consumer", "release")
#: The fields every register entry must carry.
ENTRY_FIELDS = (
    "id",
    "capability",
    "authority_repo",
    "consumer_repos",
    "owner_spec_url",
    "consumer_spec_urls",
    "decision_state",
    "receipts",
)
#: States from which on an authority and its spec links are required.
DECIDED_OR_LATER = ("DECIDED", "MIGRATING", "CLOSED")
REPO_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*\Z")
PUBLIC_URL = re.compile(r"https://github\.com/Knuckles-Team/[A-Za-z0-9_.-]+/\S+\Z")
FULL_SHA = re.compile(r"[0-9a-f]{40}\Z")
REGISTER_PATH = "specs/crossrepo-authority-governance/authority-register.json"


def _is_repo_name(value: Any) -> bool:
    return isinstance(value, str) and REPO_NAME.fullmatch(value) is not None


def _is_public_url(value: Any) -> bool:
    return isinstance(value, str) and PUBLIC_URL.fullmatch(value) is not None


def _entry_findings(entry: Any, position: int, seen_ids: set[str]) -> list[str]:
    """Schema findings for one entry: missing fields, bad types, duplicates."""
    label = f"entry {position}"
    if not isinstance(entry, dict):
        return [f"{label}: not a JSON object"]
    findings: list[str] = []
    ident = entry.get("id")
    if isinstance(ident, str) and ident.strip():
        label = f"entry {position} ({ident.strip()})"
        if ident in seen_ids:
            findings.append(f"{label}: duplicate entry ID")
        seen_ids.add(ident)
    else:
        findings.append(f"{label}: missing a stable ID")
    for field in ENTRY_FIELDS:
        if field not in entry:
            findings.append(f"{label}: missing field {field}")
    if not isinstance(entry.get("capability"), str) or not entry["capability"].strip():
        findings.append(f"{label}: missing a capability name")
    state = entry.get("decision_state")
    if state not in DECISION_STATES:
        findings.append(f"{label}: unknown decision_state {state!r}")
    consumers = entry.get("consumer_repos")
    if not isinstance(consumers, list) or not consumers:
        findings.append(f"{label}: consumer_repos must name at least one repository")
    elif len(set(consumers)) != len(consumers):
        findings.append(f"{label}: duplicate consumer name")
    if not isinstance(entry.get("receipts"), list):
        findings.append(f"{label}: receipts must be an array")
    return findings


def check_single_authority(entries: list[Any]) -> list[str]:
    """One authority per capability once any entry of it is decided or later."""
    findings: list[str] = []
    groups: dict[str, list[dict]] = {}
    for position, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            continue
        state = entry.get("decision_state")
        if state not in DECIDED_OR_LATER:
            continue
        capability = entry.get("capability")
        if isinstance(capability, str) and capability.strip():
            groups.setdefault(capability.strip(), []).append(entry)
    for capability, members in sorted(groups.items()):
        authorities = {str(member.get("authority_repo") or "") for member in members}
        if not authorities or "" in authorities:
            findings.append(
                f"capability {capability}: a decided entry names no authority_repo"
            )
        elif len(authorities) > 1:
            named = ", ".join(sorted(authorities))
            findings.append(
                f"capability {capability}: decided entries name competing "
                f"authorities: {named}"
            )
    return findings


def _affected_repos(entry: dict) -> set[str]:
    """The repositories an entry's migration affects: authority plus consumers."""
    repos: set[str] = set()
    authority = entry.get("authority_repo")
    if isinstance(authority, str) and authority:
        repos.add(authority)
    consumers = entry.get("consumer_repos")
    if isinstance(consumers, list):
        repos.update(value for value in consumers if isinstance(value, str))
    return repos


def _linked_work(
    entry: dict, kinds: tuple[str, ...], flexible: tuple[str, ...]
) -> list[str]:
    """Every affected repo needs each required kind; ``flexible`` needs one of its kinds."""
    findings: list[str] = []
    receipts = [r for r in entry.get("receipts", []) if isinstance(r, dict)]
    for repo in sorted(_affected_repos(entry)):
        held = {r.get("kind") for r in receipts if r.get("repository") == repo}
        for kind in kinds:
            if kind not in held:
                findings.append(
                    f"entry {entry.get('id', '?')}: {repo} has no {kind} receipt"
                )
        if flexible and not held & set(flexible):
            named = " or ".join(flexible)
            findings.append(
                f"entry {entry.get('id', '?')}: {repo} has no {named} receipt"
            )
    return findings


def check_linked_specs(entries: list[Any]) -> list[str]:
    """Decided entries link owner and consumer specs; migration links work."""
    findings: list[str] = []
    for position, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            continue
        state = entry.get("decision_state")
        if state not in DECIDED_OR_LATER:
            continue
        label = f"entry {position} ({entry.get('id', '?')})"
        if (
            not isinstance(entry.get("authority_repo"), str)
            or not entry["authority_repo"]
        ):
            findings.append(f"{label}: a decided entry needs one authority_repo")
        owner_spec = entry.get("owner_spec_url")
        if not isinstance(owner_spec, str) or not owner_spec:
            findings.append(f"{label}: a decided entry needs one owner_spec_url")
        consumer_specs = entry.get("consumer_spec_urls")
        if not isinstance(consumer_specs, list) or not consumer_specs:
            findings.append(f"{label}: a decided entry needs consumer_spec_urls")
        if state == "MIGRATING":
            findings.extend(_linked_work(entry, ("implementation",), ()))
        elif state == "CLOSED":
            findings.extend(
                _linked_work(entry, ("implementation", "test"), ("consumer", "release"))
            )
    return findings


def check_public_urls(entries: list[Any]) -> list[str]:
    """Public GitHub resources only; closed entries keep full merged SHAs."""
    findings: list[str] = []
    for position, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            continue
        label = f"entry {position} ({entry.get('id', '?')})"
        authority = entry.get("authority_repo")
        if authority and not _is_repo_name(authority):
            findings.append(f"{label}: authority_repo is not a public repository name")
        consumers = entry.get("consumer_repos")
        if isinstance(consumers, list):
            for repo in consumers:
                if not _is_repo_name(repo):
                    findings.append(
                        f"{label}: {repo!r} is not a public repository name"
                    )
        for field in ("owner_spec_url",):
            value = entry.get(field)
            if value and not _is_public_url(value):
                findings.append(f"{label}: {field} is not a public GitHub URL")
        specs = entry.get("consumer_spec_urls")
        if isinstance(specs, list):
            for url in specs:
                if not _is_public_url(url):
                    findings.append(
                        f"{label}: a consumer_spec_url is not public: {url!r}"
                    )
        receipts = entry.get("receipts")
        if isinstance(receipts, list):
            findings.extend(_receipt_findings(label, receipts))
        if entry.get("decision_state") == "CLOSED" and not _closed_implementation(
            entry, receipts if isinstance(receipts, list) else []
        ):
            findings.append(
                f"{label}: a closed entry needs a merged implementation receipt"
            )
    return findings


def _closed_implementation(entry: dict, receipts: list[Any]) -> bool:
    """True when a closed entry holds an implementation receipt at a full SHA."""
    return any(
        r.get("kind") == "implementation"
        and isinstance(r.get("commit"), str)
        and FULL_SHA.fullmatch(r["commit"])
        for r in receipts
    )


def _receipt_findings(label: str, receipts: list[Any]) -> list[str]:
    """One finding per receipt that is not a public full-SHA GitHub record."""
    findings: list[str] = []
    for receipt in receipts:
        if not isinstance(receipt, dict):
            findings.append(f"{label}: a receipt is not a JSON object")
            continue
        ident = receipt.get("kind", "?")
        if not _is_repo_name(receipt.get("repository")):
            findings.append(f"{label}: receipt {ident} has no public repository")
        commit = receipt.get("commit")
        if not isinstance(commit, str) or not FULL_SHA.fullmatch(commit):
            findings.append(f"{label}: receipt {ident} lacks a full 40-character SHA")
        if not _is_public_url(receipt.get("url")):
            findings.append(f"{label}: receipt {ident} has no public URL")
        if receipt.get("kind") not in RECEIPT_KINDS:
            findings.append(
                f"{label}: receipt has unknown kind {receipt.get('kind')!r}"
            )
    return findings


def validate_register(document: Any) -> list[str]:
    """One finding per violation of the register contract."""
    if not isinstance(document, dict):
        return ["register: not a JSON object"]
    findings: list[str] = []
    if document.get("schema_version") is None:
        findings.append("register: missing schema_version")
    entries = document.get("entries")
    if not isinstance(entries, list):
        findings.append("register: entries is not an array")
        return findings
    seen_ids: set[str] = set()
    for position, entry in enumerate(entries, 1):
        findings.extend(_entry_findings(entry, position, seen_ids))
    findings.extend(check_single_authority(entries))
    findings.extend(check_linked_specs(entries))
    findings.extend(check_public_urls(entries))
    return findings


def load_register(path: Path) -> Any:
    """Parse the committed register text; no second JSON loader exists."""
    return json.loads(path.read_text(encoding="utf-8"))


def register_summary(entries: list[Any]) -> str:
    """HTML list of register entries; unresolved entries never read as accepted.

    An entry with no authority is shown as unresolved with its state. A
    decided entry shows its authority repository.
    """
    items: list[str] = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        capability = escape(str(entry.get("capability") or "unnamed capability"))
        state = escape(str(entry.get("decision_state") or "?"))
        authority = entry.get("authority_repo")
        if isinstance(authority, str) and authority:
            owner = escape(authority)
        else:
            owner = "unresolved"
        items.append(f"<li>{capability}: {owner} ({state})</li>")
    if not items:
        return "<p>No authority decisions are recorded.</p>"
    return f"<ul>{''.join(items)}</ul>"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root holding the register",
    )
    args = parser.parse_args()
    path = args.root / REGISTER_PATH
    try:
        document = load_register(path)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"{path}: unreadable register ({exc})", file=sys.stderr)
        return 1
    findings = validate_register(document)
    for finding in findings:
        print(finding, file=sys.stderr)
    if findings:
        return 1
    entries = document.get("entries") if isinstance(document, dict) else []
    print(f"{path}: {len(entries)} register entries validate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
