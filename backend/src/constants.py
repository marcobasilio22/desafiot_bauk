from dotenv import load_dotenv
import os

load_dotenv()

DB_USER=os.getenv('DB_USER')
DB_PASSWORD=os.getenv('DB_PASSWORD')
DB_HOST=os.getenv('DB_HOST')
DB_PORT=os.getenv('DB_PORT')
DB_NAME=os.getenv('DB_NAME')

FRONT_URL=os.getenv('FRONT_URL')

PROJECT_PDF_PATH=os.getenv('PROJECT_PDF_PATH')
CRYPTOGRAPHY_KEY=os.getenv("CRYPTOGRAPHY_KEY")

SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")

BASE_VALUE=os.getenv("BASE_VALUE")