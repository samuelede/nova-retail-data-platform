import os

from dotenv import load_dotenv

# Load variables from the .env file into the environment
load_dotenv()

# PostgreSQL connection settings (read from .env)
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5433"),
    "database": os.getenv("DB_NAME", "retail_db"),
    "user": os.getenv("DB_USER", "retail_user"),
    "password": os.getenv("DB_PASSWORD", "retail_password"),
}
