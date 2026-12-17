from ..utils.staging_utils import write_products_data_to_db

def load_data_to_staging(df):
    write_products_data_to_db(df)