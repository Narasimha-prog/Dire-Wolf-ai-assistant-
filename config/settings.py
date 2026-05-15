import os
from pathlib import Path
from pydantic_settings import BaseSettings
from typing import Set

class ProjectSettings(BaseSettings):
    # --- Project Metadata ---
    APP_NAME: str = "Dire-Wolf-AI"
    VERSION: str = "2026.1.0"
    
    # --- Paths ---
    # Points to the root of your assistant project
    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    # Your actual coding workspace
    WORKSPACE_ROOT: str = os.path.expanduser("~/work-spaces/java-work-space")
    # Where ChromaDB saves the vector math
    DB_PATH: str = str(BASE_DIR / "memory_db")

    # --- Ollama / LLM Weights Configuration ---
    # The 'Brain' for reasoning and coding
    LLM_MODEL: str = "qwen2.5-coder:7b"
    # The 'Translator' for vector embeddings
    EMBED_MODEL: str = "nomic-embed-text"
    # Ollama API Endpoint (Default for local setup)
    OLLAMA_API_BASE: str = "http://localhost:11434"
    
    # --- Inference Parameters (How the model 'thinks') ---
    TEMPERATURE: float = 0.2  # Lower = more precise/coding focus

    CONTEXT_WINDOW: int = 32768 # Qwen 2.5 supports high context
    
    # --- File System Scoping ---
    ALLOWED_EXTENSIONS: Set[str] = {
        ".java", ".py", ".ts", ".js", 
        ".c", ".cpp", ".h", ".sh", ".yaml"
    }
    IGNORE_DIRS: Set[str] = {
        "node_modules", ".git", "venv", 
        "target", "dist", "__pycache__",".angular", ".cache", "bin", "obj",".metadata",".plugins","vendor","target", ".settings",
    }

    # --- Mobile Automation (ADB) ---
    ADB_HOST: str = "127.0.0.1"
    ADB_PORT: int = 5037

    class Config:
        case_sensitive = True

# Initialize a single instance to be used across the whole project
settings = ProjectSettings()
