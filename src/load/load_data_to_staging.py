from ..utils.staging_utils import write_data_to_staging_db

def load_data_to_staing_db(df: str, source_type: str) -> bool:
    return write_data_to_staging_db(df, source_type)