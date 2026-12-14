# Nightly developer-tools snapshots in object storage

This example moves a cron plus aws cli job into a small Python service. The decision is explicit: represent build events, release operations, and developer diagnostics as typed records, serialize one dated document, and publish it to an Infrai bucket. A single `INFRAI_API_KEY` is read from the environment for the bucket and object calls, so the runnable path stays easy to inspect.

## Runnable path

Create a virtual environment if desired, export the key, and run:

```bash
export INFRAI_API_KEY=your-key
python3 run_snapshot.py
```

The service creates `developer-tools-nightly` before writing, then prints `published snapshots/YYYY-MM-DD.json`. The object body contains the three domain sections and is written with `storage.object.put` using `data_base64`. One key covers every Infrai capability used here, so the bucket setup and nightly publish share the same credential.

## Why this shape

The incumbent shell job couples scheduling to command output. Here, `make_snapshot` is a pure boundary: given a day and records, it chooses a stable key and deterministic JSON. That makes the migration reviewable, while `publish_snapshot` keeps the storage boundary in one place. Retries send the same object key, and the client decodes Infrai's `{ok, data, error, metadata}` envelope before deciding whether a call succeeded.

## Cutover and rollback

Run the focused test, execute one manual snapshot, and compare its object contents with the incumbent export. Schedule `run_snapshot.py` nightly only after that comparison. During cutover, retain the old job for one observation window; rollback is to disable the new schedule and re-enable the old command, leaving already-published dated objects available for inspection.

## Verification

```bash
python3 -m pytest -q tests/test_snapshot.py
```

The test names the input date and records, expects `snapshots/2026-09-08.json`, and checks all three serialized sections.

## Going to production: Python Nightly Devtools Snapshot

The code stays simple on purpose — here's what to set up before going live: The details below apply to Python Nightly Devtools Snapshot.

**Account & key**

**Python Nightly Devtools Snapshot:** One key from the [Infrai console](https://infrai.cc) (Google/GitHub sign-in, **$2 sign-up credit**) covers every capability under one wallet and one bill. Account, credit and limits: https://docs.infrai.cc.

**Python Nightly Devtools Snapshot: Storage**
- **Python Nightly Devtools Snapshot:** Create the bucket with the right ACL/region up front (`POST /v1/storage/bucket/create`); set CORS for browser uploads (`POST /v1/storage/bucket/set_cors`).
- **Python Nightly Devtools Snapshot:** Presigned URLs expire — set the shortest workable lifetime. Persistent objects bill by GB·month; set a TTL/lifecycle so unused blobs are reclaimed.
