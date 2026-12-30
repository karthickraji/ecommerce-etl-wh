from pathlib import Path
from ..utils.audit_utils import compute_md5, update_audit_logs, check_audit_logs, write_audit_logs_to_db
import pandas as pd
from ..validation_and_filtering.validate_products import validate_data
from ..load.load_data_to_staging import load_data_to_staing_db
import subprocess
from datetime import datetime, timezone

def base_dir_path():
    return Path(__file__).resolve().parent.parent.parent

def extract_products():
    base_dir = base_dir_path()
    file_path = base_dir / "data" / "raw" / "products.csv"
    file_hash = compute_md5(file_path)
    if check_audit_logs(file_path):
        print(f"{file_path.name} | MD5: {file_hash} | Status: FOUND in audit logs")
    else:
        audit_log = {
            "batch_id": file_hash,
            "file_name": file_path.name,
            "rows_read": 0,
            "rows_quarantined": 0,
            "execution_status": "processing",
            "source_type": "products"
        }
        audit_log_df = pd.DataFrame([audit_log])
        write_audit_logs_to_db(audit_log_df, "products")
        extract_data_and_validate(file_path, audit_log)

def extract_data_and_validate(file_path, audit_log):
    try:
        products_df = pd.read_csv(file_path)
        audit_log["rows_read"] = len(products_df)
    except Exception as e:
        audit_log["execution_status"] = "failed"
        print(f"Error: {e}")
    else:
        audit_log["execution_status"] = "success"
        print("Product Data is extracted successfully.")
    finally:
        print("Product data extraction is completed.")

    find_valid_and_invalid_records(products_df, audit_log)
    df = pd.DataFrame([audit_log])
    update_audit_logs(df, "products")

def find_valid_and_invalid_records(products_df, audit_log):
    try: 
        invalid_products_df, valid_products_df = validate_data(products_df)
        if not invalid_products_df.empty:
            record_invalid_products(invalid_products_df)
            audit_log["rows_quarantined"] = len(invalid_products_df)
        
        if not valid_products_df.empty:
            # Current UTC date - utc_today
            valid_products_df["ingested_at"] = datetime.now(timezone.utc)
            record_valid_products(valid_products_df)
    except Exception as e:
        print(f"Product Data Validation Error: {e}")
    else:
        print("Product Data validated successfully.")
    finally:
        print("Product data validation is completed.")

def record_invalid_products(invalid_products):
    base_dir = base_dir_path()
    invalid_csv_file_path = base_dir / "data" / "quarantine" / "invalid_products.csv"
    invalid_products.to_csv(invalid_csv_file_path, index=False)

def record_valid_products(valid_products):
    status = load_data_to_staing_db(valid_products, "products")
    if status:
        base_dir = base_dir_path()
        source_file_path = base_dir / "data" / "raw" / "products.csv"
        dest_file_path = base_dir / "data" / "archive"
        result = subprocess.run(["mv", source_file_path, dest_file_path], capture_output=True, text=True, check=True)
        print("File Move -> Exit Code:", result.returncode)
        print("File Move -> Output:\n", result.stdout)
    else:
        print("There is a problem to load products data to staging db!")

if __name__== "main":
    extract_products()