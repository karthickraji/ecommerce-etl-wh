--- create tables inside 'ecommerce_etl_audit_logs' schema

--- Create the ENUM type
CREATE TYPE file_status AS ENUM ('pending', 'processing', 'success', 'failed');

--- create file_infos table
CREATE TABLE ecommerce_etl_audit_logs.file_infos (
    batch_id INT,
    file_name VARCHAR(100),
    rows_read INT,
    rows_quarantined INT,
    execution_status file_status NOT NULL DEFAULT 'pending',
    source_type VARCHAR(100),
    created_at TIMESTAMP,
    updated_at TIMESTAMP
)