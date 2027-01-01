# Changelog

All notable changes to CivicData Bridge are documented here. This project follows Keep a Changelog style and uses semantic versioning.

License note: versions already released keep the license they shipped with (AGPL-3.0-only); new versions are Apache-2.0 for code and CC BY 4.0 for documents.

## [Unreleased]

### Added

- Added ForkCommons Agent-Ready Standard v1.0 support on unreleased `main` (Level 3): `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`, operator-managed public-agent policy and per-client rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` with the `data_health` tool, and a bounded persisted audit log.
- Added `install-manifest.json` (Level 1 for the signed Windows `townlight-windows-v1.13.0.3` release; `unreleased_main_level` 3), `docs/AGENT-API.md`, and `docs/llms.txt`.
- Human-only gates block delegated agent Bearer tokens on the persisted CKAN package and publication plan workpaper routes, Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`).

### Changed

- Updated the Townlight Core dependency pin to `townlight-core==1.3.0.dev6`.
- Corrected the persisted CKAN package retrieval 503 guidance to name `CIVICDATA_PUBLICATION_DB_URL` when persistence is not configured.
- Added a bearer-token role check on the two persisted workpaper POST routes when `CIVICDATA_PUBLICATION_DB_URL` is configured (`workpaper_writer` or `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`; 401 missing/invalid token, 403 insufficient role, 503 unconfigured auth); stateless draft calls remain unchanged. Agent Access administration requires a `data_admin` bearer token mapped in `CIVICDATA_AUTH_TOKEN_ROLES`.

## [0.1.2] - 2026-04-29

### Added

- Bearer-token auth and role checks for persisted CKAN package and publication-plan retrieval via `CIVICDATA_AUTH_TOKEN_ROLES` and `civiccore.auth`.

### Changed

- Moved CivicData Bridge to `civiccore==0.4.0` so persisted retrieval protection consumes the published shared auth helper instead of a module-local bridge.
- Updated CI, release verification, docs, runtime tests, landing page, and public UI labels for the v0.1.2 dependency and auth boundary.

## [0.1.1] - 2026-04-28

### Added

- Optional SQLAlchemy-backed CKAN package draft and publication-plan workpaper records via `CIVICDATA_PUBLICATION_DB_URL`.
- CKAN package and publication-plan retrieval endpoints for persisted records.

### Changed

- Dependency-alignment release: moved CivicData Bridge to `civiccore==0.3.0` while preserving the existing v0.1.0 runtime foundation behavior.
- Updated CI, verification gates, package metadata, docs, runtime tests, landing page, and public UI labels for the v0.1.1 release.

## [0.1.0] - 2026-04-27

### Added

- CivicData Bridge package and FastAPI runtime foundation.
- Dataset field normalization helpers.
- Data-dictionary draft generation.
- CKAN/open-data package metadata draft support.
- PII/exemption redaction preflight.
- Records-retention archive bundle checklist support.
- Scheduled publication planning checklist support.
- Browser-verified public UI and docs landing page.
- Release gates for docs, tests, Ruff, build artifacts, package metadata, and placeholder imports.

### Not Shipped

- Live CKAN publication.
- BI dashboard hosting.
- Data warehouse storage.
- Autonomous redaction or exemption decisions.
- External connector runtime.
