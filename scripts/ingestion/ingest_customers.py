import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
from datetime import datetime
import uuid

load_dotenv()

dbuser = os.getenv("DB_USER")
dbpassword = os.getenv("POSTGRES_PASSWORD")
dbhost = os.getenv("DB_HOST")
dbport = os.getenv("DB_PORT")
dbname = os.getenv("DB_NAME")

DATABASE_URL = f"postgresql://{dbuser}:{dbpassword}@{dbhost}:{dbport}/{dbname}"
engine = create_engine(DATABASE_URL)

FILE_PATH = "data/raw/olist_customers_dataset.csv"

def ingest_customers():
    print("Reading CSV...")

    df = pd.read_csv(FILE_PATH)

    print(f"Rows found: {len(df)}")

    df["ingestion_time"] = datetime.now()
    df["source_file"] = "olist_customers_dataset.csv"
    df["batch_id"] = str(uuid.uuid4())

    print("Loading to bronze.customers...")

    df.to_sql(
        name="customers",
        con=engine,
        schema="bronze",
        if_exists="append",
        index=False,
        method="multi"
    )

    print("Ingestion completed successfully!")

if __name__ == "__main__":
    ingest_customers()