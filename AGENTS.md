<a id="civicdata-bridge-agent-instructions"></a>

# Townlight Data Agent Instructions

Townlight Data prepares municipal datasets for open-data review. Keep v0.1.1 honest: it drafts metadata and checklists, but it does not publish to CKAN, host dashboards, store a data warehouse, or make autonomous redaction/exemption decisions.

## Required verification

Run these before push or release:

```bash
python -m pytest -q
bash scripts/verify-docs.sh
python scripts/check-civiccore-placeholder-imports.py
python -m ruff check .
bash scripts/verify-release.sh
```

- Agent-Ready Standard v1.0 changes must keep `install-manifest.json`, `docs/AGENT-API.md`, `docs/llms.txt`, live `/llms.txt`, and `tests/test_agent_ready.py` in sync, and must pass the `agent-manifest` CI job.

## Dependency boundary

Townlight Data may depend on `townlight-core==1.3.0.dev6`. Townlight Core must never import Townlight Data Bridge. Do not import from Townlight Core placeholder packages.

## UX and documentation

Every frontend or docs change must be browser checked at desktop and mobile widths. Current-facing docs must clearly separate shipped v0.1.1 behavior from roadmap behavior.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
