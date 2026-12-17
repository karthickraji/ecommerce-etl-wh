import os
from sqlalchemy import create_engine
import pandas as pd
from typing import Any

db_url = f"postgresql+psycopg2://{os.environ["POSTGRES_USER"]}:{os.environ["POSTGRES_PASSWORD"]}@{os.environ["POSTGRES_HOST"]}:{os.environ["POSTGRES_PORT"]}/{os.environ["POSTGRES_DB"]}"
engine = create_engine(db_url)

def read_data_from_wh_db(query: str) -> dict[str, Any]:
    df = pd.read_sql(query, engine)