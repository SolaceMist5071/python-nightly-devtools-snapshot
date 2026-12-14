from datetime import date

from src.infrai_client import InfraiClient
from src.snapshot_service import BuildEvent, DeveloperDiagnostic, ReleaseOperation, publish_snapshot


def main() -> None:
    bucket = "developer-tools-nightly"
    client = InfraiClient()
    client.ensure_bucket(bucket)
    key = publish_snapshot(
        client,
        bucket,
        date.today(),
        [BuildEvent("build-1042", "sdk", "passed")],
        [ReleaseOperation("release-88", "2.4.0", "production")],
        [DeveloperDiagnostic("diag-7", "info", "cache warmed")],
    )
    print(f"published {key}")


if __name__ == "__main__":
    main()

