import sys
from config import settings
from core import Brain, Memory
from tools import CodeScanner

class DireWolf:
    def __init__(self):
        # Initializing our "Beans"
        self.memory = Memory()
        self.brain = Brain()
        self.scanner = CodeScanner()

    def boot_up(self):
        """Standard startup sequence."""
        print(f"🐺 {settings.APP_NAME} v{settings.VERSION} is waking up...")
        print(f"📍 Workspace: {settings.WORKSPACE_ROOT}")
        print("-" * 30)

    def run(self):
        self.boot_up()
        
        while True:
            try:
                # 1. Get User Input (like a Scanner(System.in) in Java)
                user_query = input("\n[Admin] > ").strip()

                if user_query.lower() in ["exit", "quit", "bye"]:
                    print("🐺 Dire-Wolf going to sleep. Goodbye.")
                    break

                if user_query.lower() == "scan":
                    print("🔍 Scanning workspace for code changes...")
                    result = self.scanner.scan_workspace()
                    print(f"✅ {result}")
                    continue

                # 2. Retrieval: Search Memory for relevant code context
                print("🧠 Thinking...")
                context_snippets = self.memory.search(user_query, limit=3)

                # 3. Generation: Brain generates answer using query + context
                response = self.brain.generate_response(user_query, context_snippets)
                
                print(f"\n🐺 Dire-Wolf:\n{response}")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error in main loop: {e}")

# The Python "Public Static Void Main" entry point
if __name__ == "__main__":
    assistant = DireWolf()
    assistant.run()
