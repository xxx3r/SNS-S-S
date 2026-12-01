"""December extends the Wheel v3 window without expanding delegated authority."""

import json
from pathlib import Path

from automation.standing import validate_standing_policy


STANDING = Path(__file__).resolve().parents[1] / "automation" / "standing"


def test_december_preserves_november_wheel_v3_authority():
    november = json.loads((STANDING / "2026-11.v3.json").read_text())
    december = json.loads((STANDING / "2026-12.v3.json").read_text())
    validate_standing_policy(december)

    assert december["authority"] == "explicit-human"
    assert december["review_at"] == "2026-12-15T18:00:00Z"
    assert december["expires_at"] == "2027-01-01T07:00:00Z"
    for field in ("research_scopes", "roles", "budget_caps", "required_checks"):
        assert december[field] == november[field], field
