import sqlite3
import pandas as pd

from config import RAW_DATA_PATH, PROJECT_ROOT


DATABASE_PATH = PROJECT_ROOT / "database" / "churn.db"
TABLE_NAME = "customer_churn"

DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_DATA_PATH)

connection = sqlite3.connect(DATABASE_PATH)
df.to_sql(TABLE_NAME, connection, if_exists="replace", index=False)
connection.close()

print("Database created successfully")
print("Database path:", DATABASE_PATH)
print("Table name:", TABLE_NAME)
print("Rows loaded:", len(df))