"""
🔧 EvoDataAgent Configuration
Configuración centralizada para el agente de análisis de datos
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# ========================================
# 🗄️ DATABASE CONFIGURATION (PostgreSQL)
# ========================================
DB_TYPE = "postgresql"
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "analytics")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Connection pool settings
DB_POOL_SIZE = int(os.getenv("DB_POOL_SIZE", "5"))
DB_MAX_OVERFLOW = int(os.getenv("DB_MAX_OVERFLOW", "10"))
DB_POOL_TIMEOUT = int(os.getenv("DB_POOL_TIMEOUT", "30"))

# Build connection string
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# ========================================
# 📱 WHATSAPP CLOUD API (Meta)
# ========================================
WA_PHONE_NUMBER_ID = os.getenv("WA_PHONE_NUMBER_ID")
WA_ACCESS_TOKEN    = os.getenv("WA_ACCESS_TOKEN")
WA_VERIFY_TOKEN    = os.getenv("WA_VERIFY_TOKEN", "evodata_verify")
WA_APP_SECRET      = os.getenv("WA_APP_SECRET")

# ========================================
# 🔗 MCP SERVER CONFIGURATION
# ========================================
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8002/sse")

# ========================================
# 💾 STORAGE CONFIGURATION
# ========================================
STORAGE_BACKEND = os.getenv("STORAGE_BACKEND", "local")  # local, s3, azure (futuro)
STORAGE_SAVE_FILES = os.getenv("STORAGE_SAVE_FILES", "true").lower() == "true"
STORAGE_CLEANUP_DAYS = int(os.getenv("STORAGE_CLEANUP_DAYS", "7"))

# ========================================
# 🎤 OPENAI WHISPER API CONFIGURATION
# ========================================
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "whisper-1")  # OpenAI API model
WHISPER_LANGUAGE = os.getenv("WHISPER_LANGUAGE", "es")  # Spanish by default
CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4o")  # Main model for intent and chat

# ========================================
# 🎤 TEXT-TO-SPEECH (ELEVENLABS)
# ========================================
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "21m00Tcm4TlvDq8ikWAM")  # Rachel (Spanish)
ENABLE_VOICE_RESPONSES = os.getenv("ENABLE_VOICE_RESPONSES", "false").lower() == "true"
VOICE_RESPONSE_MAX_CHARS = int(os.getenv("VOICE_RESPONSE_MAX_CHARS", "500"))

# ========================================
# 📊 VISUALIZATION SETTINGS
# ========================================
PLOT_DPI = int(os.getenv("PLOT_DPI", "150"))  # Quality for PNG exports
PLOT_STYLE = os.getenv("PLOT_STYLE", "seaborn-v0_8-darkgrid")
CHART_DEFAULT_WIDTH = int(os.getenv("CHART_DEFAULT_WIDTH", "12"))
CHART_DEFAULT_HEIGHT = int(os.getenv("CHART_DEFAULT_HEIGHT", "6"))

# Color palettes
COLOR_PALETTE_PRIMARY = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", 
                         "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf"]

# ========================================
# 📁 FILE PATHS
# ========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMP_DIR = os.path.join(BASE_DIR, "temp")
EXPORTS_DIR = os.path.join(BASE_DIR, "exports")
LOGS_DIR = os.path.join(BASE_DIR, "logs")

# NOTE: Los directorios se inicializan en el startup del servidor para evitar efectos secundarios en config.

# ========================================
# 🔐 SECURITY SETTINGS
# ========================================
MAX_QUERY_TIMEOUT = int(os.getenv("MAX_QUERY_TIMEOUT", "30"))  # seconds
MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", "25"))  # WhatsApp limit
RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "10"))
RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", "60"))  # seconds

# NOTE: Estas constantes son marcadores para el futuro


# Forbidden SQL keywords (blacklist for destructive operations)
FORBIDDEN_SQL_KEYWORDS = [
    "DROP", "DELETE", "TRUNCATE", "ALTER", "CREATE", "INSERT", "UPDATE",
    "GRANT", "REVOKE", "EXEC", "EXECUTE", "CALL"
]

# ========================================
# 📝 LOGGING CONFIGURATION
# ========================================
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = "json"  # json or text
LOG_MAX_BYTES = 10 * 1024 * 1024  # 10MB
LOG_BACKUP_COUNT = 5

# ========================================
# 🌐 FILE DELIVERY SETTINGS
# ========================================
# FILE_DELIVERY_METHOD can be: "both", "attachment", "url"
FILE_DELIVERY_METHOD = os.getenv("FILE_DELIVERY_METHOD", "both")
FILE_SERVER_URL = os.getenv("FILE_SERVER_URL", "http://localhost:8001/exports")

# ========================================
# 🔌 SERVER PORTS
# ========================================
WEBHOOK_SERVER_PORT = int(os.getenv("WEBHOOK_SERVER_PORT", "5000"))
FILE_SERVER_PORT = int(os.getenv("FILE_SERVER_PORT", "8001"))

# ========================================
# 🧠 AGENT BEHAVIOR
# ========================================
AGENT_NAME = "EvoDataAgent"
AGENT_VERSION = "1.0.0"
DEFAULT_LANGUAGE = "es"  # Spanish
RESPONSE_TIMEOUT = int(os.getenv("RESPONSE_TIMEOUT", "60"))  # seconds


# ========================================
# 📊 EXCEL EXPORT DEFAULTS
# ========================================
EXCEL_AUTHOR = os.getenv("EXCEL_AUTHOR", "EvoDataAgent")
EXCEL_COMPANY = os.getenv("EXCEL_COMPANY", "Your Company")
EXCEL_DEFAULT_SHEET_NAME = "Datos"

# ========================================
# 🎨 BRANDING
# ========================================
COMPANY_NAME = os.getenv("COMPANY_NAME", "Your Company")
COMPANY_COLOR_PRIMARY = "#1f77b4"
COMPANY_COLOR_SECONDARY = "#ff7f0e"
COMPANY_LOGO_PATH = os.path.join(BASE_DIR, "assets", "logo.png")

# ========================================
# 🔍 DEBUG MODE
# ========================================
DEBUG_MODE = os.getenv("DEBUG_MODE", "False").lower() == "true"
VERBOSE_LOGGING = os.getenv("VERBOSE_LOGGING", "False").lower() == "true"
