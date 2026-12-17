import hashlib
import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text

db_url = f"postgresql+psycopg2://{os.environ["POSTGRES_USER"]}:{os.environ["POSTGRES_PASSWORD"]}@{os.environ["POSTGRES_HOST"]}:{os.environ["POSTGRES_PORT"]}/{os.environ["POSTGRES_DB"]}"
engine = create_engine(db_url)

def compute_md5(file_path: Path) -> str:
    """Computes the MD5 hash using Python 3.11+ file_digest."""
    with file_path.open("rb") as f:
        return hashlib.file_digest(f, "md5").hexdigest()

def check_audit_logs(file_hash: str) -> bool:
    """Checks if the file hash exists in the audit logs."""
    file_hash = compute_md5(file_hash)
    audit_logs = read_audit_logs_from_db(file_hash)
    return file_hash in audit_logs

def read_audit_logs_from_db(batch_id: str) -> bool:
    query = f"SELECT batch_id from ecommerce_etl_audit_logs.file_infos where batch_id ={batch_id}"
    df = pd.read_sql(query, engine)

def write_audit_logs_to_db(df: str) -> bool:
    df.to_sql(
        name="ecommerce_etl_audit_logs.file_infos",  # Target table name
        con=engine,  # SQLAlchemy engine
        if_exists="replace",  # Options: 'fail', 'replace', 'append'
        index=False,  # Prevents writing the DataFrame index as a column
    )
    print("Data inserted successfully!")
    return True

def update_audit_logs(df: str) -> bool:
    update_sql = text(""" 
        UPDATE ecommerce_etl_audit_logs.file_infos 
        SET rows_read = :rows_read,
            rows_quarantined = :rows_quarantined,
            execution_status = :execution_status
        WHERE batch_id = :batch_id
    """)

    with engine.begin() as conn: # .begin() automatically commits the transaction
        conn.execute(update_sql, df)

    print("Data updated successfully!")
    return True

