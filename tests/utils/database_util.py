"""
This module is used to migrate the database to the latest version.
"""

# from alembic import command, config
import alembic


def migrate_to_db(
    script_location, ini_file="alembic.ini", connection=None, revision="head"
):
    """
    This function is used to migrate the database to the latest version.
    """
    alembic_config = alembic.config.Config(ini_file)
    if connection:
        print(f"Migrating to {revision} with connection {connection}")
        alembic_config.config_ini_section = "testdb"
        alembic.command.upgrade(alembic_config, revision)
