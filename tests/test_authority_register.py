"""The duplicate-authority register validates as one public contract.

Verifies ORG-AUTH-R001 through ORG-AUTH-R005. Fixtures are inline dictionaries;
the committed register validates clean in every test run.
"""

import json
from pathlib import Path

from scripts.authority_register import (
    DECISION_STATES,
    RECEIPT_KINDS,
    register_summary,
    validate_register,
)
from scripts.public_spec_report import render

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "specs/crossrepo-authority-governance/authority-register.json"
OWNER_SPEC = "https://github.com/Knuckles-Team/arbora/blob/main/specs/example/spec.md"
CONSUMER_SPEC = (
    "https://github.com/Knuckles-Team/overstory/blob/main/specs/example/spec.md"
)
FULL_SHA = "a" * 40


def entry(**changes):
    """A valid PROPOSED entry; tests override one field at a time."""
    base = {
        "id": "AUTH-001",
        "capability": "example capability",
        "authority_repo": "",
        "consumer_repos": ["arbora"],
        "owner_spec_url": "",
        "consumer_spec_urls": [],
        "decision_state": "PROPOSED",
        "receipts": [],
    }
    base.update(changes)
    return base


def register(*entries):
    return {"schema_version": 1, "entries": list(entries)}


def receipt(kind="implementation", repository="arbora", commit=FULL_SHA):
    return {
        "kind": kind,
        "repository": repository,
        "commit": commit,
        "url": f"https://github.com/Knuckles-Team/{repository}/commit/{commit}",
    }


# spec: ORG-AUTH-R001
def test_register_schema_rejects_missing_fields_and_unknown_states():
    assert validate_register(register()) == []
    assert validate_register(register(entry())) == []
    findings = validate_register({"entries": []})
    assert any("schema_version" in text for text in findings)
    findings = validate_register(register({"id": "AUTH-001"}))
    assert any("missing field capability" in text for text in findings)
    findings = validate_register(register(entry(), entry()))
    assert any("duplicate entry ID" in text for text in findings)
    findings = validate_register(register(entry(consumer_repos=["arbora", "arbora"])))
    assert any("duplicate consumer name" in text for text in findings)
    findings = validate_register(register(entry(decision_state="ACCEPTED")))
    assert any("unknown decision_state" in text for text in findings)
    assert set(DECISION_STATES) == {"PROPOSED", "DECIDED", "MIGRATING", "CLOSED"}
    assert set(RECEIPT_KINDS) == {"implementation", "test", "consumer", "release"}
    committed = json.loads(REGISTER.read_text(encoding="utf-8"))
    assert validate_register(committed) == []


# spec: ORG-AUTH-R002
def test_one_authority_per_capability_once_decided():
    decided = entry(
        authority_repo="arbora",
        decision_state="DECIDED",
        owner_spec_url=OWNER_SPEC,
        consumer_spec_urls=[CONSUMER_SPEC],
    )
    assert validate_register(register(decided)) == []
    rival = entry(
        id="AUTH-002",
        authority_repo="medulla",
        decision_state="DECIDED",
        owner_spec_url=OWNER_SPEC,
        consumer_spec_urls=[CONSUMER_SPEC],
    )
    findings = validate_register(register(decided, rival))
    assert any("competing authorities" in text for text in findings)
    assert any("arbora" in text and "medulla" in text for text in findings)
    closed = entry(
        id="AUTH-003",
        capability="example capability",
        authority_repo="scion-sdk",
        decision_state="CLOSED",
        owner_spec_url=OWNER_SPEC,
        consumer_spec_urls=[CONSUMER_SPEC],
        receipts=[
            receipt(repository="scion-sdk"),
            receipt("test", "scion-sdk"),
            receipt("consumer", "scion-sdk"),
        ],
    )
    findings = validate_register(register(decided, closed))
    assert any("competing authorities" in text for text in findings)


# spec: ORG-AUTH-R003
def test_decided_entry_links_owner_and_consumer_specs():
    decided = entry(
        authority_repo="arbora",
        decision_state="DECIDED",
        owner_spec_url=OWNER_SPEC,
        consumer_spec_urls=[CONSUMER_SPEC],
    )
    assert validate_register(register(decided)) == []
    findings = validate_register(
        register(entry(authority_repo="arbora", decision_state="DECIDED"))
    )
    assert any("owner_spec_url" in text for text in findings)
    findings = validate_register(
        register(
            entry(
                authority_repo="arbora",
                decision_state="DECIDED",
                owner_spec_url=OWNER_SPEC,
            )
        )
    )
    assert any("consumer_spec_urls" in text for text in findings)
    migrating = entry(
        authority_repo="arbora",
        decision_state="MIGRATING",
        owner_spec_url=OWNER_SPEC,
        consumer_spec_urls=[CONSUMER_SPEC],
        consumer_repos=["arbora", "overstory"],
        receipts=[receipt()],
    )
    findings = validate_register(register(migrating))
    assert any("overstory has no implementation receipt" in text for text in findings)


# spec: ORG-AUTH-R004
def test_register_rejects_non_public_urls_and_short_shas():
    good = entry(
        authority_repo="arbora",
        decision_state="CLOSED",
        owner_spec_url=OWNER_SPEC,
        consumer_spec_urls=[CONSUMER_SPEC],
        receipts=[receipt(), receipt("test"), receipt("consumer")],
    )
    assert validate_register(register(good)) == []
    findings = validate_register(
        register(entry(owner_spec_url="https://gitlab.example.com/arbora/spec"))
    )
    assert any("not a public GitHub URL" in text for text in findings)
    findings = validate_register(
        register(entry(consumer_repos=["https://arbora.example.org"]))
    )
    assert any("not a public repository name" in text for text in findings)
    short = entry(
        authority_repo="arbora",
        decision_state="CLOSED",
        owner_spec_url=OWNER_SPEC,
        consumer_spec_urls=[CONSUMER_SPEC],
        receipts=[receipt(commit="abc1234"), receipt("test"), receipt("consumer")],
    )
    findings = validate_register(register(short))
    assert any("full 40-character SHA" in text for text in findings)
    assert any("merged implementation receipt" in text for text in findings)


# spec: ORG-AUTH-R005
def test_proposed_entry_without_owner_is_accepted_and_shown_unresolved():
    proposed = entry(capability="orphan obligation", consumer_repos=["arbora", "tuig"])
    assert validate_register(register(proposed)) == []
    summary = register_summary([proposed])
    assert "orphan obligation" in summary
    assert "unresolved" in summary
    assert "accepted" not in summary.lower()
    page = render({}, [], register=[proposed])
    assert "Authority register" in page
    assert "orphan obligation" in page
    assert "unresolved" in page
