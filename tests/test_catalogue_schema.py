"""Every question block validates against the serving contract
(ORG-CATALOGUE-R012.3).

Each question's metadata block in catalogue/questions.md carries its id,
class, required connectors (empty for native), the agent prompts it uses, its
competency query, its hop dependency graph and its approval steps, so arbora
can serve the question as a prompt (ARBORA-FLEET-R099). The block validates
against contracts/usecase-question.schema.json; this file carries a minimal
draft 2020-12 validator covering the keywords the schema uses, so the check
stays offline with the standard library and pytest only.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "contracts" / "usecase-question.schema.json"
QUESTIONS_MD = ROOT / "catalogue" / "questions.md"

_PY_TYPES = {
    "object": dict,
    "array": list,
    "string": str,
    "null": type(None),
}


def _isinstance_of(value, type_name):
    if type_name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if type_name == "boolean":
        return isinstance(value, bool)
    if type_name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return isinstance(value, _PY_TYPES[type_name])


def _resolve(schema, root):
    while isinstance(schema, dict) and "$ref" in schema:
        ref = schema["$ref"]
        assert ref.startswith("#/"), f"unsupported $ref {ref!r}"
        node = root
        for part in ref[2:].split("/"):
            node = node[part]
        schema = node
    return schema


def _validate(value, schema, root, path):
    schema = _resolve(schema, root)
    if "enum" in schema:
        assert value in schema["enum"], f"{path}: {value!r} is not in the enum"
    if "const" in schema:
        assert value == schema["const"], (
            f"{path}: {value!r} is not the const {schema['const']!r}"
        )
    if "type" in schema:
        types = schema["type"]
        if isinstance(types, str):
            types = [types]
        assert any(_isinstance_of(value, t) for t in types), (
            f"{path}: expected {' or '.join(types)}, got {type(value).__name__}"
        )
    if isinstance(value, dict):
        for required in schema.get("required", []):
            assert required in value, f"{path}: missing required property {required}"
        properties = schema.get("properties", {})
        for key, sub_value in value.items():
            if key in properties:
                _validate(sub_value, properties[key], root, f"{path}.{key}")
            elif schema.get("additionalProperties") is False:
                raise AssertionError(f"{path}: unknown property {key!r}")
    if isinstance(value, list):
        if "minItems" in schema:
            assert len(value) >= schema["minItems"], (
                f"{path}: {len(value)} items, need >= {schema['minItems']}"
            )
        if "maxItems" in schema:
            assert len(value) <= schema["maxItems"], (
                f"{path}: {len(value)} items, need <= {schema['maxItems']}"
            )
        if schema.get("uniqueItems"):
            seen = {json.dumps(item, sort_keys=True) for item in value}
            assert len(seen) == len(value), f"{path}: items are not unique"
        items = schema.get("items")
        if items is not None:
            for index, item in enumerate(value):
                _validate(item, items, root, f"{path}[{index}]")
    if isinstance(value, str):
        if "pattern" in schema:
            assert re.search(schema["pattern"], value), (
                f"{path}: {value!r} does not match {schema['pattern']!r}"
            )
        if "minLength" in schema:
            assert len(value) >= schema["minLength"], (
                f"{path}: shorter than minLength {schema['minLength']}"
            )
    if isinstance(value, int) and not isinstance(value, bool) and "minimum" in schema:
        assert value >= schema["minimum"], (
            f"{path}: {value} is below the minimum {schema['minimum']}"
        )


def _question_metas():
    text = QUESTIONS_MD.read_text(encoding="utf-8")
    metas = []
    for block in re.findall(r"```json\n(.*?)```", text, flags=re.DOTALL):
        meta = json.loads(block)
        if isinstance(meta, dict) and str(meta.get("id", "")).startswith("UC-Q"):
            metas.append(meta)
    return metas


# spec: ORG-CATALOGUE-R012.3
def test_the_schema_carries_the_serving_fields():
    """The contract schema is a draft 2020-12 schema that requires exactly the
    fields arbora needs to serve a question as a prompt — including the hop
    dependency graph (the after list) and the approval steps."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    assert schema.get("$schema", "").startswith("https://json-schema.org/draft/"), (
        "the schema is not a draft JSON Schema"
    )
    assert schema.get("$id"), "the schema carries no $id"
    assert schema.get("title"), "the schema carries no title"
    required = set(schema.get("required", []))
    for field in (
        "id",
        "class",
        "connectors",
        "agents",
        "competency_question",
        "hops",
        "actions",
        "proof_obligation",
    ):
        assert field in required, f"the schema does not require {field}"
    hop_required = schema["$defs"]["hop"]["required"]
    assert "after" in hop_required, "the hop schema does not require the after list"
    assert "join_evidence" in hop_required, (
        "the hop schema does not require the join evidence"
    )


# spec: ORG-CATALOGUE-R012.3
def test_every_question_block_validates():
    """Every question's metadata block in catalogue/questions.md validates
    against contracts/usecase-question.schema.json (QUESTION_METADATA_INVALID
    otherwise)."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    metas = _question_metas()
    assert metas, "questions.md carries no question"
    for meta in metas:
        try:
            _validate(meta, schema, schema, meta.get("id", "?"))
        except AssertionError as exc:
            raise AssertionError(
                f"QUESTION_METADATA_INVALID: {meta.get('id', '?')}: {exc}"
            ) from exc
