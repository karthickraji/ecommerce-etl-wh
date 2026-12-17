import pandas as pd

def validate_data(df):
    # 1. Define validation rules (True = Invalid / Failed)
    # Check for null or empty/whitespace-only strings
    missing_order_id = (
        (df["order_id"].isna()) | (df["order_id"].astype(str).str.strip() == "")
    )
    missing_customer_id = (
        (df["customer_id"].isna()) | (df["customer_id"].astype(str).str.strip() == "")
    )

    missing_product_id = (
            (df["product_id"].isna()) | (df["product_id"].astype(str).str.strip() == "")
        )

    # Coerce to numeric first in case strings snuck into the price column
    numeric_total_amount = pd.to_numeric(df["total_amount"], errors="coerce")
    invalid_total_amount = (numeric_total_amount.isna()) | (numeric_total_amount < 0)

    # Coerce to numeric first in case strings snuck into the price column
    numeric_unit_price = pd.to_numeric(df["unit_price"], errors="coerce")
    invalid_unit_price = (numeric_unit_price.isna()) | (numeric_unit_price < 0)

    # Coerce to numeric first in case strings snuck into the price column
    numeric_order_value = pd.to_numeric(df["order_value"], errors="coerce")
    invalid_order_value = (numeric_order_value.isna()) | (numeric_order_value < 0)

    # Coerce timestamps; unparseable formats become NaT (Not a Time)
    parsed_ts = pd.to_datetime(df["order_date"], errors="coerce")
    invalid_timestamp = parsed_ts.isna()

    # Combine conditions into a single error mask
    is_invalid = missing_order_id | missing_customer_id | missing_product_id | invalid_total_amount | invalid_unit_price | invalid_order_value | invalid_timestamp

    # Optional: Record exact failure reasons for easier debugging/auditing
    reasons = []
    for idx in df.index:
        row_errors = []
        if missing_order_id[idx]:
            row_errors.append("missing_order_id")
        if missing_customer_id[idx]:
            row_errors.append("missing_customer_id")
        if missing_product_id[idx]:
            row_errors.append("missing_product_id")
        if invalid_total_amount[idx]:
            row_errors.append("invalid_or_negative_total_amount")
        if invalid_unit_price[idx]:
            row_errors.append("invalid_or_negative_unit_price")
        if invalid_order_value[idx]:
            row_errors.append("invalid_or_negative_order_value")
        if invalid_timestamp[idx]:
            row_errors.append("malformed_timestamp")

        reasons.append("; ".join(row_errors))

    df["error_reason"] = reasons

    # Split and route the rows
    invalid_df = df[is_invalid].copy()
    valid_df = df[~is_invalid].drop(columns=["error_reason"])
    
    # Cast valid dataframe columns to their proper types before saving
    valid_df["total_amount"] = invalid_total_amount[~is_invalid]
    valid_df["unit_price"] = invalid_total_amount[~is_invalid]
    valid_df["order_value"] = invalid_total_amount[~is_invalid]
    valid_df["order_date"] = parsed_ts[~is_invalid]
    
    return invalid_df, valid_df
