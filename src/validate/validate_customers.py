import pandas as pd

def validate_data(df):
    # 1. Define validation rules (True = Invalid / Failed)
    # Check for null or empty/whitespace-only strings
    missing_id = (
        (df["customer_id"].isna()) | (df["customer_id"].astype(str).str.strip() == "")
    )

    # Coerce to numeric first in case strings snuck into the price column
    numeric_total_spent = pd.to_numeric(df["total_spent"], errors="coerce")
    invalid_toal_spent = (numeric_total_spent.isna()) | (numeric_total_spent < 0)

    # Coerce timestamps; unparseable formats become NaT (Not a Time)
    parsed_ts = pd.to_datetime(df["registration_date"], errors="coerce")
    invalid_timestamp = parsed_ts.isna()

    # Combine conditions into a single error mask
    is_invalid = missing_id | invalid_toal_spent | invalid_timestamp

    # Optional: Record exact failure reasons for easier debugging/auditing
    reasons = []
    for idx in df.index:
        row_errors = []
        if missing_id[idx]:
            row_errors.append("missing_customer_id")
        if invalid_toal_spent[idx]:
            row_errors.append("invalid_or_negative_price")
        if invalid_timestamp[idx]:
            row_errors.append("malformed_timestamp")

        reasons.append("; ".join(row_errors))

    df["error_reason"] = reasons

    # Split and route the rows
    invalid_df = df[is_invalid].copy()
    valid_df = df[~is_invalid].drop(columns=["error_reason"])
    
    # Cast valid dataframe columns to their proper types before saving
    valid_df["total_spent"] = invalid_toal_spent[~is_invalid]
    valid_df["registration_date"] = parsed_ts[~is_invalid]
    
    return invalid_df, valid_df
