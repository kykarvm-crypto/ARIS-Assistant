from pathlib import Path


OLLAMA_URL = "http://localhost:11434"

DEFAULT_MODEL = "llama3.2"


BASE_DIR = Path(__file__).resolve().parent.parent


DATABASE_PATH = BASE_DIR / "data" / "memory.db"


MAX_MEMORY_RESULTS = 10


WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800