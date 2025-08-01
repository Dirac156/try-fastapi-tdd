"""
This module is used to define the fixtures for the tests.
"""

import os

import pytest
from sqlalchemy import create_engine

from tests.utils.database_util import migrate_to_db
from tests.utils.docker_utils import start_database_container


@pytest.fixture(scope="session", autouse=True)
def db_session():
    """
    This fixture is used to start the database container.
    """
    container = start_database_container()

    engine = create_engine(os.getenv("TEST_DATABASE_URL"))

    with engine.begin() as conn:
        migrate_to_db("migrations", connection=conn)

    yield container
    # container.stop()
    # container.remove()
