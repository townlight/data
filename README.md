<a id="civicdata-bridge"></a>

# Townlight Data

Townlight Data is the Townlight open-data preparation module. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now). Version 0.2.0 ships the local package, FastAPI runtime, deterministic helper functions, optional database-backed publication workpaper (a staff working document that is never published) records, bearer-token protection for persisted retrieval, tests, release gates, public documentation, and browser-verified sample UI for preparing municipal datasets before human-approved publication.

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

Townlight Windows 1.13.0.3 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.3 Windows beta.

> Townlight Data 0.2.0 is packaged with Windows beta 1.13.0.3. Windows 1.9.2.1 does not include Data. See the [GitHub release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Windows staff workflow

In Townlight Data 0.2.0, included in Townlight Windows beta 1.13.0.3, existing Contracts grants let staff select signed agreements and preview only contract ID, title, vendor, start/expiration. An admin explicitly confirms the actual SHA-256 preview before an unattended queue sends to the configured resident Portal. Status states cover selection, hash confirmation, queueing, acknowledgement, correction, and withdrawal. No public link appears until the receiving portal acknowledges. Public outputs include CSV, JSON, and dictionary. Corrections proceed through a new review; withdrawal removes anonymous downloads when delivered. Legacy standalone staff workpaper APIs remain separate.

## Standalone workpapers

- Dataset field normalization for CKAN-friendly names, date/time hints, and geospatial-review notes.
- Data-dictionary draft generation from source schema metadata.
- CKAN/open-data package metadata drafts with license and redaction blockers.
- Optional SQLAlchemy-backed CKAN package and publication-plan workpaper records through `CIVICDATA_PUBLICATION_DB_URL`.
- Bearer-token protection for persisted CKAN package and publication-plan retrieval through `CIVICDATA_AUTH_TOKEN_ROLES`.
- PII/exemption preflight review that blocks readiness until staff review clears findings.
- Records-retention archive bundle checklist support.
- Scheduled publication planning checklists that require human approval.
- FastAPI endpoints, health check, static public UI, and release verification scripts.

## Not shipped yet

- Live CKAN publication or API writeback.
- BI dashboards or dashboard hosting.
- Data warehouse storage or long-term operational data storage beyond archive-bundle planning.
- Autonomous redaction or automatic exemption decisions.
- External connector runtime, approval queues, or Townlight Records exemption-engine integration.
- Staff SSO and role-based publication approvals. v0.2.0 protects persisted retrieval only; broader workflow auth comes later.

## Developer setup (not needed for the Windows installer)

Townlight Data v0.2.0 is pinned to `townlight-core==1.3.0.dev7`.

```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m uvicorn townlight_data.main:app --host 127.0.0.1 --port 8137
```

Open `http://127.0.0.1:8137/civicdata` for the browser sample and `http://127.0.0.1:8137/docs` for FastAPI docs.

Set `CIVICDATA_PUBLICATION_DB_URL` to persist CKAN package drafts and publication plans. Set `CIVICDATA_AUTH_TOKEN_ROLES` to a JSON token-to-role map before exposing persisted retrieval or writes. Without the database variable, Townlight Data remains deterministic and stateless. Without the auth variable, persisted retrieval and write endpoints return actionable `503` guidance. With auth configured, anonymous callers receive `401` and callers without an allowed role receive `403`.

## API surface

- `GET /` reports current product state and boundaries.
- `GET /health` reports `civicdata` and `civiccore` versions.
- `GET /civicdata` renders the public sample page.
- `POST /api/v1/civicdata/normalize` normalizes field metadata.
- `POST /api/v1/civicdata/data-dictionary` drafts data-dictionary entries.
- `POST /api/v1/civicdata/ckan-package` drafts CKAN package metadata.
- `GET /api/v1/civicdata/ckan-package/{package_id}` retrieves a persisted CKAN package draft when both persistence and retrieval auth are configured.
- `POST /api/v1/civicdata/redaction-review` flags PII/exemption review needs.
- `POST /api/v1/civicdata/archive-bundle` prepares records-retention archive checklists.
- `POST /api/v1/civicdata/publication-plan` prepares human-approved publication checklists.
- `GET /api/v1/civicdata/publication-plan/{plan_id}` retrieves a persisted publication plan when both persistence and retrieval auth are configured.

## Verification

```bash
python -m pytest -q
bash scripts/verify-docs.sh
python scripts/check-civiccore-placeholder-imports.py
python -m ruff check .
bash scripts/verify-release.sh
```

## Agent-Ready Standard v1.0

Townlight Data implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Signed Windows release `townlight-windows-v1.13.0.3`:** Level 1. `install-manifest.json` describes the signed MSI, checksums, silent install, headless bootstrap, and `/health` probe; the MSI ships Townlight Data 0.2.0 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Core 1.3.0.dev7):** Level 3. Adds `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`, operator-managed public-agent policy and per-client rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `data_health`), and a bounded persisted audit log.
- **Public routes:** `GET /health` (exempt), `GET /`, `GET /civicdata`, and public compute POST routes `POST /api/v1/civicdata/normalize`, `/data-dictionary`, `/redaction-review`, `/archive-bundle`.
- **Operator controls (API-only on unreleased `main`; dedicated UI/CLI pending):** `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `/api/v1/agent/audit`, secured by the existing bearer token contract (`Authorization: Bearer <token>` with the `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`; missing/invalid token 401, insufficient role including `workpaper_reader`-only tokens 403, unconfigured auth 503).
- **Human-only gates:** delegated agent Bearer tokens are blocked on the persisted CKAN package and publication plan workpaper routes (`POST/GET /api/v1/civicdata/ckan-package`, `POST/GET /api/v1/civicdata/publication-plan`), Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). When `CIVICDATA_PUBLICATION_DB_URL` is configured, the two workpaper POST routes persist and require a bearer token with the `workpaper_writer` or `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`, and the GET retrieval routes require a bearer token with the `workpaper_reader` or `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`; stateless draft calls remain unchanged.
- Turning public agent access off returns `403 public_agents_disabled` on the shared public routes (`/`, `/civicdata`, and the public compute POST routes) and discovery (`/llms.txt`, `/api/v1/public/openapi.json`) for human visitors until it is turned back on; `/health`, `/robots.txt`, and the persisted workpaper routes keep working.
- See [docs/AGENT-API.md](docs/AGENT-API.md), [docs/llms.txt](docs/llms.txt), and [install-manifest.json](install-manifest.json).

## Licensing

Code: Apache-2.0. See [LICENSE](LICENSE). Documentation is CC BY 4.0 unless otherwise noted. Townlight Data is designed for local municipal operation and does not require outbound runtime calls in the default profile.
