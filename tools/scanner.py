import os
from pathlib import Path
from config import settings
from core import Memory

class CodeScanner:
    def __init__(self):
        self.memory = Memory()
        self.allowed = settings.ALLOWED_EXTENSIONS
        self.ignored = settings.IGNORE_DIRS

    def scan_workspace(self):
        """Walks through the filesystem and indexes code."""
        workspace = Path(settings.WORKSPACE_ROOT)
        count = 0
        print(f"🚀 Starting scan in: {workspace}")
        for root, dirs, files in os.walk(workspace):
            # Java Developer Tip: This modifies the 'dirs' list in-place 
            # to skip folders like 'venv' or 'node_modules'
            dirs[:] = [d for d in dirs if d not in self.ignored]

            for file in files:
                file_path = Path(root) / file
                if file_path.suffix in self.allowed:
                    self._index_file(file_path)
                    count += 1
        
        return f"Successfully indexed {count} files."

    def _index_file(self, path: Path):
        """Reads a file, chunks it, and sends it to Memory."""
        try:
            base_chunk_id = f"{path}_0"
            existing = self.memory.collection.get(ids=[base_chunk_id])
            
            if existing and existing['ids']:
                # skip the file entirely if it's already safely stored on the SSD
                print(f"  [SKIP] {path.name} is already indexed on SSD.")
                return
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 1. Define Chunk Size (Approx 5000 chars is safe for 8k tokens)
            chunk_size = 3000 
            
            # 2. Slice the content into chunks using a list comprehension
            # This is the [start:stop] slicing we discussed!
            chunks = [content[i:i + chunk_size] for i in range(0, len(content), chunk_size)]
            # VERBOSE LOGGING: See if it's working
            print(f"  [VERBOSE] Indexing {path.name}: {len(chunks)} chunks found.")
            
            for idx, chunk in enumerate(chunks):
                # Create metadata for THIS specific chunk
                metadata = {
                    "source": str(path),
                    "extension": path.suffix,
                    "filename": path.name,
                    "chunk_index": idx  # Helps the AI know the order
                }
                
                # 3. Create a unique ID for each chunk
                # We append the index to the path so they don't overwrite each other
                chunk_id = f"{path}_{idx}"
                
                self.memory.save(text=chunk, metadata=metadata, doc_id=chunk_id)
                
        except Exception as e:
            print(f"Skipping {path}: {e}")