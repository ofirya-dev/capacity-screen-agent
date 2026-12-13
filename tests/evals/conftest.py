from __future__ import annotations

import pytest

from capacity_screen.analytics.kpis import KpiTable
from capacity_screen.analytics.store import Store
from capacity_screen.evals.golden import REPO_ROOT


@pytest.fixture(scope="session")
def real_table() -> KpiTable:
    """The committed data snapshot, which the golden set is written against."""
    return KpiTable(Store(REPO_ROOT / "data" / "snapshot"))
