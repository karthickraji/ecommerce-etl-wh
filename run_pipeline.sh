#!/bin/bash

# Stop execution if any command fails
set -e

# Project directory
PROJECT_DIR="/home/karthick/ecommerce-etl-wh"

# Navigate to project
cd "$PROJECT_DIR"

# Load environment variables
set -a
source .env
set +a

echo "=================================="
echo "E-commerce ETL Pipeline Started"
echo "=================================="


echo "Environment: $ENVIRONMENT"
echo "Database: $POSTGRES_DB"

# Step 1: Start PostgreSQL container
echo "Starting PostgreSQL container..."

docker compose down -v

docker compose up -d db

# Step 2: Wait for PostgreSQL
echo "Checking PostgreSQL readiness..."

TIMEOUT=60
ELAPSED=0

until docker compose exec -T db \
    pg_isready -U "$DB_ADMIN" -d postgres -q; do

    if [ "$ELAPSED" -ge "$TIMEOUT" ]; then
        echo "ERROR: PostgreSQL startup timeout!"
        exit 1
    fi

    sleep 3
    ELAPSED=$((ELAPSED + 3))
done

echo "PostgreSQL is ready!"

# Step 3: Initialize database
echo "Initializing database..."

uv run python -m database.initialize


# Step 4: Execute ETL pipeline
echo "Executing ETL pipeline..."

uv run python -m src.pipeline

echo "=================================="
echo "E-commerce ETL Pipeline Completed"
echo "=================================="