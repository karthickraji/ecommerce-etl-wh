from ..models.raw_customers import RawCustomers
import pandas as pd

def validate_data(df):
    valid_records = []
    invalid_records = []
        
    for record in df.to_dict(orient="records"):
        validated = RawCustomers(**record)
        
        try:
            valid_records.append(validated.model_dump())
        except Exception as error:
            invalid_records.append({
                "record": record,
                "error": str(error)
            })
        
    invalid_df = pd.DataFrame(invalid_records)
    valid_df = pd.DataFrame(valid_records)

    return invalid_df, valid_df
