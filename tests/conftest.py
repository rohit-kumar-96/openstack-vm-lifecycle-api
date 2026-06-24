import sys
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT_DIR))


@pytest.fixture(autouse=True)
def reset_mock_provider():
    from app.providers.mock_provider import VM_STORE

    VM_STORE.clear()
    yield
    VM_STORE.clear()
