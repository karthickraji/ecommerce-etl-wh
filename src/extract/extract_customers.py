import pandas as pd
import subprocess
from datetime import datetime, timezone

from pathlib import Path
from ..utils.audit_utils import compute_md5, check_audit_logs, write_audit_logs_to_db, update_audit_logs
from ..validation_and_filtering.validate_customers import validate_data
from ..load.load_data_to_staging import load_data_to_staing_db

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
    find_valid_and_invalid_records(df, file_hash)
    

def find_valid_and_invalid_records(df, file_hash):
    data = {
        "batch_id": file_hash,
        "rows_read": len(df),
        "rows_quarantined": len(invalid_df)
    }
    
    try: 
        invalid_df, valid_df = validate_data(df)
        data["rows_quarantined"] = len(invalid_df)
        # Current UTC date - utc_today
        valid_df["ingested_at"] = datetime.now(timezone.utc)
        load_data_to_staing_db(valid_df, "customers")
        invalid_df.to_csv("../data/quarantine/invalid_customers.csv", index=False)
        result = subprocess.run("mv ../data/customers.csv ../data/archive/.", capture_output=True, text=True, check=True)
        print("File Move -> Exit Code:", result.returncode)
        print("File Move -> Output:\n", result.stdout)
    except Exception as e:
        data["execution_status"] = "failed"
        print(f"Error: {e}")
    else:
        data["execution_status"] = "success"
        print("Customer Data cleaned successfully.")
    finally:
        print("Execution complete.")
        
    df = pd.DataFrame(data)
    update_audit_logs(df)

if __name__== "main":
    process_incoming_files("../data/raw/customers.csv")