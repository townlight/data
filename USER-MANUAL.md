<a id="civicdata-bridge-user-manual"></a>

# Townlight Data User Manual

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

Townlight Windows 1.13.0.3 is a signed Suite package; Data, Budget, and Grants were first bundled in Windows 1.9.3.1 and remain in the current signed 1.13.0.3 Windows beta.

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Non-technical staff guide

Townlight Data helps a city prepare datasets before they are published to an open-data portal. It is a preparation and review tool with an optional saved workpaper (a staff working document that is never published) for CKAN package and publication-plan drafts, not an automatic publishing robot.

### What staff can do today

1. Review source fields and normalize them into clear open-data names.
2. Draft a data dictionary so residents understand what each field means.
3. Prepare CKAN-style package metadata for a future open-data portal handoff.
4. Run a deterministic preflight for PII or exempt-record field names.
5. Create an archive bundle checklist tied to records-retention schedules.
6. Draft a publication checklist for recurring datasets.
7. Retrieve saved CKAN package and publication-plan workpapers when IT enables persistence and retrieval auth.

### Required human review

Every dataset still needs staff approval before publication. Staff must confirm the source-system owner, redaction/exemption status, open-data license, retention schedule, and publication target.

### What v0.2.0 does not do

Townlight Data does not publish directly to CKAN, does not host dashboards, does not store a data warehouse, does not make legal exemption decisions, and does not redact records automatically.

## IT and technical guide

### Runtime

The standalone API runs as a local Python service on the city host.

Set `CIVICDATA_PUBLICATION_DB_URL` to enable SQLAlchemy-backed CKAN package draft and publication-plan records. Set `CIVICDATA_AUTH_TOKEN_ROLES` to a JSON token-to-role map before exposing persisted retrieval or writes. Leave the database variable unset for deterministic stateless operation.

### Architecture

```mermaid
flowchart LR
  A[Source schema export] --> B[CivicData normalization]
  B --> C[Data dictionary draft]
  B --> D[PII/exemption preflight]
  C --> E[CKAN package metadata draft]
  D --> E
  E --> F[Staff approval]
  F --> G[Future CKAN handoff]
  B --> H[Archive bundle checklist]
```

### Endpoints

The public endpoints are listed in `README.md`. All v0.2.0 endpoints are deterministic and local. They do not perform live connector calls or publish data to external services. Persisted retrieval and write endpoints require both `CIVICDATA_PUBLICATION_DB_URL` and `CIVICDATA_AUTH_TOKEN_ROLES`.

### Dependency contract

Townlight Data depends on `townlight-core==1.3.0.dev6`. Townlight Core must not import Townlight Data Bridge.

## Windows staff workflow

In Townlight Data 0.2.0, included in Townlight Windows beta 1.13.0.3, existing Contracts grants let staff select signed agreements and preview only contract ID, title, vendor, start/expiration. An admin explicitly confirms the actual SHA-256 preview before an unattended queue sends to the configured resident Portal. Status states cover selection, hash confirmation, queueing, acknowledgement, correction, and withdrawal. No public link appears until the receiving portal acknowledges. Public outputs include CSV, JSON, and dictionary. Corrections proceed through a new review; withdrawal removes anonymous downloads when delivered. Legacy standalone staff workpaper APIs remain separate.

## Agent-Ready Standard v1.0

### For Non-Technical Users

Townlight Data publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public agents can read the root status JSON and the public open-data preparation page at `/civicdata`, and use the public data helper POST routes (`/api/v1/civicdata/normalize`, `/data-dictionary`, `/redaction-review`, `/archive-bundle`). AI model training crawlers are off by default.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are part of the unreleased standalone service API on `main`, not the Windows app. Turning public-agent access off also pauses the shared public routes (`/`, `/civicdata`, and the public data helper POST routes) for human visitors until it is turned back on; `/health` and `/robots.txt` stay available, and the persisted workpaper routes keep working. Delegated agent access is off until a staff operator mints a scoped token and enables it. The persisted CKAN package and publication plan workpaper routes (`POST/GET /api/v1/civicdata/ckan-package`, `POST/GET /api/v1/civicdata/publication-plan`), Agent Access controls, and API documentation pages are blocked for delegated agent tokens. When `CIVICDATA_PUBLICATION_DB_URL` is configured, the two workpaper POST routes require a bearer token with the `workpaper_writer` or `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`, the GET retrieval routes require a bearer token with the `workpaper_reader` or `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`, and Agent Access controls require a `data_admin` bearer token mapped in `CIVICDATA_AUTH_TOKEN_ROLES`.

### For IT and Technical Staff

- Discovery endpoints: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes (policy and shared per-client rate limit): `GET /`, `GET /civicdata`, and `POST /api/v1/civicdata/normalize`, `POST /api/v1/civicdata/data-dictionary`, `POST /api/v1/civicdata/redaction-review`, `POST /api/v1/civicdata/archive-bundle`; `GET /health` and `GET /robots.txt` are exempt.
- Persisted workpaper routes (agent tokens blocked; not public and not rate-limited): `POST /api/v1/civicdata/ckan-package`, `GET /api/v1/civicdata/ckan-package/{package_id}`, `POST /api/v1/civicdata/publication-plan`, `GET /api/v1/civicdata/publication-plan/{plan_id}`. Agent tokens are blocked on all four. The POST routes persist a workpaper when `CIVICDATA_PUBLICATION_DB_URL` is configured (stateless otherwise); when it is configured, the POST routes require a bearer token with the `workpaper_writer` or `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`, and the GET retrieval routes require a bearer token with the `workpaper_reader` or `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`.
- Operator controls (human operator bearer session: `Authorization: Bearer <token>` with the `data_admin` role mapped in `CIVICDATA_AUTH_TOKEN_ROLES`; unconfigured auth 503, missing/invalid token 401, insufficient role including `workpaper_reader`-only tokens 403; API-only on unreleased `main`, dedicated UI/CLI pending): `GET/PUT /api/v1/agent/policy`, `GET/POST /api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `GET /api/v1/agent/audit`.
- API docs and docs assets (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`): agent tokens blocked.
- Delegated MCP endpoint: `POST /api/v1/agent/mcp` (JSON-RPC 2.0; default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `data_health`).
- Environment defaults: `CIVICDATA_PUBLIC_AGENTS_ENABLED` (default true), `CIVICDATA_AI_TRAINING_ALLOWED` (default false), `CIVICDATA_DELEGATED_AGENTS_ENABLED` (default false), the rate-limit environment variable documented in `docs/AGENT-API.md` (default 60), `CIVICDATA_AGENT_ACCESS_PATH` (sidecar path). Invalid boolean values fail closed; invalid rate-limit values fall back to 60; once the sidecar exists, it wins over environment defaults.
- See `docs/AGENT-API.md` for the full route and policy reference, and `install-manifest.json` for the Windows 1.13.0.3 Level 1 manifest.

### Architecture

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Disc["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Disc --> Public["Public routes: /, /health, /civicdata, public helper POST routes"]
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer token, default off)"]
  Operator["Human operator (data_admin bearer token)"] --> Controls["Agent Access API: policy, tokens, audit"]
  Controls --> Sidecar["Agent Access sidecar (policy, tokens, audit log)"]
  Sidecar --> Policy["Public-agent OFF switch and shared rate limit"]
  Policy --> Public
  Sidecar --> MCP
```
