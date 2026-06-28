import pytest

from app.config import BASE_DIR
from app.database import engine
from app.etl import load_financial_records_to_db


@pytest.fixture(scope="session", autouse=True)
def prepare_test_database():
    db_path = BASE_DIR / "financial_fpa.db"

    engine.dispose()

    if db_path.exists():
        db_path.unlink()

    load_financial_records_to_db()

    yield

    engine.dispose()