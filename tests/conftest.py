"""Configure test isolation for Townlight Data tests."""

import os
import tempfile
from pathlib import Path

import pytest

os.environ.pop("TOWNLIGHT_PROFILE_ROOT", None)
os.environ.pop("CIVICDATA_PUBLICATION_DB_URL", None)
os.environ.pop("CIVICDATA_AUTH_TOKEN_ROLES", None)
os.environ.pop("CIVICDATA_PUBLIC_AGENTS_ENABLED", None)
os.environ.pop("CIVICDATA_AI_TRAINING_ALLOWED", None)
os.environ.pop("CIVICDATA_DELEGATED_AGENTS_ENABLED", None)
os.environ.pop("CIVICDATA_AGENT_RATE_LIMIT_PER_MINUTE", None)
os.environ["CIVICDATA_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"townlight-data-test-{os.getpid()}.json"
)
os.environ["CIVICDATA_TESTING"] = "1"

import townlight_data.main as main_module


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    yield
