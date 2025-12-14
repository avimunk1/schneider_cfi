-- Database initialization script for Schneider CFI
-- This runs automatically when PostgreSQL container starts for the first time

-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Verify extension is installed
SELECT * FROM pg_extension WHERE extname = 'vector';

-- Create initial tables (will be expanded in Phase 1)
-- For now, just ensure the database and extension are ready

-- Log initialization
DO $$
BEGIN
    RAISE NOTICE 'Schneider CFI database initialized successfully';
    RAISE NOTICE 'pgvector extension enabled';
END $$;

