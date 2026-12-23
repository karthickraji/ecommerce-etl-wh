from ..utils.processed_db_utils import write_data_to_processed_db

def load_data_to_processed_db(df: str, source_type: str) -> bool:
    write_data_to_processed_db(df, source_type)