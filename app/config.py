import os
import snowflake.connector
from dotenv import load_dotenv
load_dotenv()
SNOWFLAKE_CONFIG={
    "user": os.getenv("SF_USER"),
    "password": os.getenv("SF_PASSWORD"),
    "account": os.getenv("SF_ACCOUNT"),
    "warehouse": "compute_wh",
    "database": "SNOWFLAKE",
    "schema": "ACCOUNT_USAGE"
}
MODEL_NAME = "mistral-large"