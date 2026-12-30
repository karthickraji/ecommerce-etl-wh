from ..models.raw_customers import RawCustomers
import pandas as pd
from pydantic import ValidationError

def validate_data(df):
    valid_records = []
    invalid_records = []
        
    for record in df.to_dict(orient="records"):
        try:
            valid_row = RawCustomers.model_validate(record)
            valid_records.append(valid_row)
        except ValidationError as error:
            invalid_records.append({
                "raw_data": record,
                "error": error.errors(include_url=False) # Clean JSON-serializable list of errors
            })
        
    invalid_df = pd.DataFrame(invalid_records)
    valid_df = pd.DataFrame(valid_records)

    return invalid_df, valid_df
