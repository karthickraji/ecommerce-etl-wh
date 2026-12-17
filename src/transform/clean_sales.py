import pandas as pd
from ..utils.audit_utils import update_audit_logs
from ..validate.validate_customers import validate_data
from ..load.load_customers import load_data_to_staging
import subprocess

def clean_data(df, file_hash):
    data = {
        "batch_id": file_hash,
        "rows_read": len(df)
    }

    try:
        invalid_df, valid_df = validate_data(df)
        data["rows_quarantined"] = len(invalid_df) 
        load_data_to_staging(valid_df)  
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