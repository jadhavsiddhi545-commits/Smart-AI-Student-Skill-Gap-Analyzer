
import os

# Project configuration
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Flask Configuration
SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "smart-ai-development-key"
)

# Upload Configuration
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
MAX_CONTENT_LENGTH = 5 * 1024 * 1024

# MySQL Database Configuration
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = ""
MYSQL_DATABASE = "skill_gap_analyzer"
MYSQL_PORT = 3306
