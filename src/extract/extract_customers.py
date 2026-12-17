from pathlib import Path
from ..utils.audit_utils import compute_md5, check_audit_logs, write_audit_logs_to_db
import pandas as pd
from ..transform import clean_customers

def process_incoming_files(file_path: str):
    file_hash = compute_md5(file_path)
    if check_audit_logs(file_path):
        print(f"{file_path.name} | MD5: {file_hash} | Status: FOUND in audit logs")
    else:
        data = {
            "batch_id": file_hash,
            "file_name": file_hash.name,
            "rows_read": 0,
            "rows_quarantined": 0,
            "execution_status": "processing",
            "source_type": "customers"
        }
        df = pd.DataFrame(data)
        write_audit_logs_to_db(df)
        data_extraction_and_clean(file_path, file_hash)

def data_extraction_and_clean(file_path, file_hash):
    df = pd.read_csv(file_path)
    clean_customers(df, file_hash)

if __name__== "main":
    process_incoming_files("../data/raw/customers.csv")