import base64
import json
from dataclasses import asdict, dataclass
from datetime import date
from typing import Iterable

from .infrai_client import InfraiClient


@dataclass(frozen=True)
class BuildEvent:
    event_id: str
    repository: str
    status: str


@dataclass(frozen=True)
class ReleaseOperation:
    release_id: str
    version: str
    environment: str


@dataclass(frozen=True)
class DeveloperDiagnostic:
    diagnostic_id: str
    severity: str
    message: str


def make_snapshot(day: date, events: Iterable[BuildEvent], releases: Iterable[ReleaseOperation], diagnostics: Iterable[DeveloperDiagnostic]) -> tuple[str, bytes]:
    document = {
        "snapshot_date": day.isoformat(),
        "build_events": [asdict(item) for item in events],
        "release_operations": [asdict(item) for item in releases],
        "developer_diagnostics": [asdict(item) for item in diagnostics],
    }
    key = f"snapshots/{day.isoformat()}.json"
    return key, json.dumps(document, sort_keys=True, separators=(",", ":")).encode()


def publish_snapshot(client: InfraiClient, bucket: str, day: date, events: Iterable[BuildEvent], releases: Iterable[ReleaseOperation], diagnostics: Iterable[DeveloperDiagnostic]) -> str:
    key, payload = make_snapshot(day, events, releases, diagnostics)
    encoded = base64.b64encode(payload).decode("ascii")
    client.put_object(bucket, key, encoded)
    return key
