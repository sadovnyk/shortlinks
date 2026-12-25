"""Ці тести працюють зі справжнім Postgres з DATABASE_URL.

Перед запуском потрібні міграції: alembic upgrade head
Увага: таблиця links очищається перед кожним тестом.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete

from app.db import SessionLocal
from app.main import app
from app.models import Link


@pytest.fixture
def client():
    with SessionLocal() as session:
        session.execute(delete(Link))
        session.commit()
    with TestClient(app, follow_redirects=False) as test_client:
        yield test_client
