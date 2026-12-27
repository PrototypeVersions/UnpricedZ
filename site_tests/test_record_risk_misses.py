import json

import pytest

from site_tools.record_risk_misses import record_expired_windows


def test_calendar_reconciliation_preserves_existing_records(tmp_path):
    forecasts = tmp_path / "forecasts"
    forecasts.mkdir()
    for date in ("2026-12-18", "2026-12-21", "2026-12-24"):
        (forecasts / f"{date}.json").write_text("{}")
    operations = tmp_path / "operations"
    operations.mkdir()
    existing = operations / "2026-12-22-missed.json"
    existing.write_text('{"source":"original operation"}')

    assert record_expired_windows(tmp_path, "2026-12-24T14:29:59Z") == []
    assert record_expired_windows(tmp_path, "2026-12-26T15:00:00Z") == ["2026-12-23"]
    record = json.loads((operations / "2026-12-23-missed.json").read_bytes())
    assert record["at"] == "2026-12-26T15:00:00+00:00"
    assert record["entryOpen"] == "2026-12-24T14:30:00+00:00"
    assert record_expired_windows(tmp_path, "2026-12-29T14:30:00Z") == ["2026-12-28"]
    assert existing.read_text() == '{"source":"original operation"}'
    assert len(list(forecasts.glob("*.json"))) == 3


def test_deadline_itself_counts_as_expired_after_christmas(tmp_path):
    forecasts = tmp_path / "forecasts"
    forecasts.mkdir()
    (forecasts / "2026-12-23.json").write_text("{}")
    assert record_expired_windows(tmp_path, "2026-12-28T14:29:59Z") == []
    assert record_expired_windows(tmp_path, "2026-12-28T14:30:00Z") == ["2026-12-24"]


def test_reconciliation_requires_clock_and_live_launch(tmp_path):
    with pytest.raises(ValueError, match="timezone"):
        record_expired_windows(tmp_path, "2026-12-28")
    assert record_expired_windows(tmp_path, "2026-12-28T15:00:00Z") == []
