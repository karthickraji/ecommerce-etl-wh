import pandas as pd

def validate_data(df):
    # 1. Define validation rules (True = Invalid / Failed)
    # Check for null or empty/whitespace-only strings
    missing_id = (
        (df["product_id"].isna()) | (df["product_id"].astype(str).str.strip() == "")
    )

    # Coerce to numeric first in case strings snuck into the price column
    numeric_selling_price = pd.to_numeric(df["selling_price"], errors="coerce")
    invalid_selling_price = (numeric_selling_price.isna()) | (numeric_selling_price < 0)

   
    # Combine conditions into a single error mask
    is_invalid = missing_id | invalid_selling_price

    # Optional: Record exact failure reasons for easier debugging/auditing
    reasons = []
    for idx in df.index:
        row_errors = []
        if missing_id[idx]:
            row_errors.append("missing_product_id")
        if invalid_selling_price[idx]:
            row_errors.append("invalid_or_negative_selling_price")

        reasons.append("; ".join(row_errors))

    df["error_reason"] = reasons

    # Split and route the rows
    invalid_df = df[is_invalid].copy()
    valid_df = df[~is_invalid].drop(columns=["error_reason"])
    
    # Cast valid dataframe columns to their proper types before saving
    valid_df["selling_price"] = invalid_selling_price[~is_invalid]
    
    return invalid_df, valid_df
