
import os
import re
import pandas as pd
from sqlalchemy import create_engine, types

# ----------------------------------
# 1. MySQL Configuration
# ----------------------------------

MYSQL_USER = "root"
MYSQL_PASSWORD = "your_password"
MYSQL_HOST = "localhost"
MYSQL_PORT = 3306

DATABASE_NAME = "retail_dataset"

# Folder containing CSV files
FOLDER_PATH = r"AdventureWorkDataSet"



# ----------------------------------
# 2. Create MySQL Database
# ----------------------------------

# Connect to MySQL server (without database)
server_url = (
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/"
)

server_engine = create_engine(server_url)

with server_engine.connect() as connection:
    connection.exec_driver_sql(
        f"CREATE DATABASE IF NOT EXISTS `{DATABASE_NAME}`"
    )

print(f"Database '{DATABASE_NAME}' is ready.")

# ----------------------------------
# 3. Connect to Target Database
# ----------------------------------

database_url = (
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/{DATABASE_NAME}"
)

engine = create_engine(database_url)


# ----------------------------------
# 4. Read and Upload CSV Files
# ----------------------------------

for file in os.listdir(FOLDER_PATH):

    if file.lower().endswith(".csv"):

        file_path = os.path.join(FOLDER_PATH, file)

        # Generate table name from filename
        table_name = os.path.splitext(file)[0].lower()

        # Sanitize table name
        table_name = re.sub(r"\W+", "_", table_name)

        print(f"\nProcessing: {file}")

        try:
            # Read CSV
            df = pd.read_csv(file_path)

            # Clean column names
            df.columns = [
                re.sub(r"\W+", "_", col.strip().lower())
                for col in df.columns
            ]

            # Upload to MySQL
            df.to_sql(
                name=table_name,
                con=engine,
                if_exists="replace",
                index=False,
                chunksize=1000
            )

            print(
                f"Uploaded successfully: {table_name} "
                f"({len(df)} rows)"
            )

        except Exception as e:
            print(f"Error uploading {file}: {e}")


# ----------------------------------
# 5. Close Connections
# ----------------------------------

engine.dispose()
server_engine.dispose()

print("\nAll CSV files processed.")
print(f"Database: {DATABASE_NAME}")
