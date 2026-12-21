"""The lab's default voyage days come from the latest Friday on which both voyages can be priced."""

from ffabasis import content, hedge


def test_a_week_without_rates_or_bunkers_is_skipped(monkeypatch):
    days = {"C3": 76.5224, "C5": 29.2518}
    monkeypatch.setattr(
        hedge, "voyage_on", lambda _panel, route, day: None if day == "2026-12-11" else {"days": days[route]}
    )
    monkeypatch.setattr(content.td3c, "quarter_end_strips", lambda _marks: [])
    panel = {"routes": {"2026-11-27": {}, "2026-12-04": {}, "2026-12-11": {}}, "sec_marks": [], "curves": {}}
    lab = content.lab_defaults(panel, {"curves": []})
    assert lab["voyage_days_on"] == "2026-12-04"
    assert lab["voyage_days"] == {"C3": 76.522, "C5": 29.252, "5TC trip": 29.252}
