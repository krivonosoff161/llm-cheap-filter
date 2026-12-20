from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
# Review changes to the prose as well as the structured fields.
INTRO_SHA256 = "c379482aad46916e1d98b98f098c49b2eaca8c9dc42c8081e959bebefe7249c1"
EXPECTED = {
    "kind": "repository-map/v1",
    "repository": "llm-cheap-filter",
    "stable_ref": "main",
    "task_ref": "codex/*",
    "grants": [],
}


def _unique(items: list[tuple[str, object]]) -> dict[str, object]:
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("ambiguous map")
    return result


def _parse_map(text: str) -> object:
    prefix, marker, payload = text.partition("```json\n")
    raw, end, trailing = payload.partition("\n```")
    if not marker or not end or trailing.strip():
        raise ValueError("ambiguous map")
    if hashlib.sha256(prefix.encode("utf-8")).hexdigest() != INTRO_SHA256:
        raise ValueError("ambiguous map")
    return json.loads(raw, object_pairs_hook=_unique)


def test_map_rejects_an_extra_document_or_instruction() -> None:
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for changed in (
        text + text,
        text + "\nextra instruction",
        "```txt\nextra\n```\n" + text,
        "Additional prose.\n" + text,
        text.replace("no permissions", "all permissions"),
    ):
        with pytest.raises(ValueError, match="ambiguous"):
            _parse_map(changed)


def test_repository_map_is_descriptive_and_grants_nothing() -> None:
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert _parse_map(text) == EXPECTED
    for entry in ("src", "tests", "docs", "README.md", "pyproject.toml", ".github/workflows"):
        assert (ROOT / entry).exists()


@pytest.mark.parametrize(
    "change",
    [
        {"grants": ["write"]},
        {"stable_ref": "codex/*"},
        {"task_ref": "main"},
        {"override": True},
        {"repository": "other"},
    ],
)
def test_map_rejects_grants_and_mixed_identity(change: dict[str, object]) -> None:
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    prefix, _, _ = text.partition("```json\n")
    altered = prefix + "```json\n" + json.dumps({**EXPECTED, **change}) + "\n```"
    assert _parse_map(altered) != EXPECTED


def test_duplicate_grants_are_ambiguous() -> None:
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    prefix, _, _ = text.partition("```json\n")
    with pytest.raises(ValueError, match="ambiguous"):
        _parse_map(prefix + '```json\n{"grants":["write"],"grants":[]}\n```')
