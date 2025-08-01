#!/bin/bash

export PGUSER="postgres"

# Create the database only if it doesn't exist
psql -tc "SELECT 1 FROM pg_database WHERE datname = 'inventory'" | grep -q 1 || psql -c "CREATE DATABASE inventory"

# Enable uuid-ossp extension (this must run *inside* the 'inventory' database)
psql -d inventory -c "CREATE EXTENSION IF NOT EXISTS \"uuid-ossp\""
