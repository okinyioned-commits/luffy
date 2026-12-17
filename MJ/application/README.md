# MJ executable prototype

This is the first runnable application layer for MJ. It uses Python 3 and SQLite from the standard library; no external packages are required.

## Run locally
From the repository root:

```bash
cd application
python -m unittest discover -s tests -v
python server.py
```

The API listens only on localhost at `http://127.0.0.1:8765`. The SQLite database is created at `application/data/mj.sqlite3`.

## Endpoints
- `GET /health` — health and record counts.
- `GET /sources` — registered sources.
- All `POST` routes return `503` and are disabled until authentication, role checks, validation and reviewer-attributed audit controls are implemented.
- `GET /resources?q=...` — search metadata.
- `GET /resources/{id}` — retrieve a metadata record.
- `GET /resources/{id}/audit` — view audit events.

## Safety and limits
This prototype does not crawl external websites, authenticate to subscription platforms, download third-party files, or provide production authentication. It does not bypass paywalls or access controls. New sources are registered as `proposed`, never `active`. Retrieval is fail-closed and cannot be enabled by a client-supplied Boolean. HTTP write routes are disabled and return `503` until server-side authentication, role/entitlement checks, rights evidence, request validation and reviewer-attributed audit controls are implemented. Keep the service on loopback. This is a safety containment patch, not production security approval.
