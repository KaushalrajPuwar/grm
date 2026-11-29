"""The identifier is called National ID everywhere the model can read.

No model and no server: if the legacy name is anywhere in the prompts, the field
guide or the beneficiary records, the model will be handed it and may repeat it.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src" / "grm"
# Matches the legacy name and its common misspellings without spelling it out.
LEGACY_ID_TERM = re.compile(r"a+dh+a+r", re.IGNORECASE)
MODEL_INPUTS = sorted(
    [*SRC.glob("prompts/*.md"), *SRC.glob("data/beneficiaries/*.json"), *SRC.rglob("*.py")]
)


@pytest.mark.parametrize("path", MODEL_INPUTS, ids=lambda p: str(p.relative_to(SRC)))
def test_no_legacy_id_name(path: Path):
    text = path.read_text(encoding="utf-8")
    hits = [n for n, line in enumerate(text.splitlines(), 1) if LEGACY_ID_TERM.search(line)]
    assert not hits, f"{path.relative_to(SRC)} still names the legacy ID on lines {hits}"


def test_field_guide_names_national_id():
    from grm.beneficiary360.field_semantics import FIELD_SEMANTICS

    assert "National ID" in FIELD_SEMANTICS
    assert "national_id_last4" in FIELD_SEMANTICS
