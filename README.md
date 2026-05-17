# Dire-Wolf-ai-assistant-
Ai assistant 
```
Dire-Wolf-ai-assistant/
├── main.py                 # Entry point: The Manager/Orchestrator
├── config/                 # Configuration & Environment
│   ├── __init__.py
│   └── settings.py         # Model names, DB paths, ADB ports
├── core/                   # The "Intelligence" Layer (Plumbing)
│   ├── __init__.py
│   ├── brain.py            # LLM Logic (Ollama interaction)
│   └── memory.py           # Vector DB Logic (ChromaDB)
├── agents/                 # Specialized "Personalities"
│   ├── __init__.py
│   ├── coder_agent.py      # Logic for Java/Python/Embedded tasks
│   └── system_agent.py     # OS automation & Shell scripts
├── tools/                  # The "Hands" (External Bridges)
│   ├── __init__.py
│   ├── mobile_tool.py      # ADB/Android bridge
│   ├── terminal_tool.py    # Subprocess/Shell bridge
│   └── scanner_tool.py     # File indexing/RAG tools
├── memory_db/              # ChromaDB persistent storage (Vector DB)
├── logs/                   # System & Task logs for debugging
└── venv/                   # Python 3.14 Environment
````