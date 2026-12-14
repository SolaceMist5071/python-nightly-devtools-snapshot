from datetime import date

from src.snapshot_service import BuildEvent, DeveloperDiagnostic, ReleaseOperation, make_snapshot


def test_snapshot_has_stable_key_and_domain_sections():
    key, payload = make_snapshot(
        date(2026, 9, 8),
        [BuildEvent("b1", "cli", "passed")],
        [ReleaseOperation("r1", "1.2.3", "staging")],
        [DeveloperDiagnostic("d1", "warning", "slow test")],
    )
    assert key == "snapshots/2026-09-08.json"
    text = payload.decode()
    assert '"build_events":[{"event_id":"b1"' in text
    assert '"release_operations":[{"environment":"staging"' in text
    assert '"developer_diagnostics":[{"diagnostic_id":"d1"' in text

