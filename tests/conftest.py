import pytest
from unittest.mock import AsyncMock, MagicMock


@pytest.fixture(autouse=True)
def mock_database_pool(monkeypatch):
    mock_pool = MagicMock()
    mock_pool.close = AsyncMock()

    mock_create_pool = AsyncMock(return_value=mock_pool)

    monkeypatch.setattr(
        "api.main.create_db_pool",
        mock_create_pool
    )
