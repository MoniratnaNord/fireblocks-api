import os
from dotenv import load_dotenv

load_dotenv()

FIREBLOCKS_API_KEY = os.getenv("FIREBLOCKS_API_KEY")
FIREBLOCKS_SECRET_KEY_PATH = os.getenv("FIREBLOCKS_SECRET_KEY_PATH")
FIREBLOCKS_ENV = os.getenv("FIREBLOCKS_ENV", "sandbox")
SWAGGER_USERNAME = os.getenv("SWAGGER_USERNAME", "admin")
SWAGGER_PASSWORD = os.getenv("SWAGGER_PASSWORD", "password123")