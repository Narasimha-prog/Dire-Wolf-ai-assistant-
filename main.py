import sys
from config import settings
from core import Brain, Memory, ask_question
from tools import CodeScanner

class DireWolf:
    def __init__(self):
        self.memory = Memory()
        self.brain = Brain()
        self.scanner = CodeScanner()

    def boot_up(self):
        print(f"🐺 {settings.APP_NAME} v{settings.VERSION} is waking up...")
        print(f"📍 Workspace: {settings.WORKSPACE_ROOT}")
        print("-" * 30)

    def run(self):
        self.boot_up()
        
        while True:
            try:
                user_query = input("\n[Admin] > ").strip()

                if not user_query:
                    continue

                if user_query.lower() in ["exit", "quit", "bye"]:
                    print("🐺 Dire-Wolf going to sleep. Goodbye.")
                    break

                if user_query.lower() == "scan":
                    print("🔍 Scanning workspace for code changes...")
                    result = self.scanner.scan_workspace()
                    print(f"✅ {result}")
                    continue

                elif user_query.lower() == 'chat':
                    print("\nEntering Chat Mode. Type 'back' to go back to main menu.")
                    while True:
                        query = input("\n[User Chat] > ").strip()
                        if query.lower() == 'back':
                            break
                        if not query:
                            continue
                            
                        print("🔍 Searching SSD / Contextualizing...")
                        # FIXED: Only accepting a single string return value here
                        answer = ask_question(query)
                        print(f"\n[Dire-Wolf] > {answer}")
                    
                    # FIXED: Forces the loop back to the start instead of falling through
                    continue 

                # Anything that isn't scan or chat gets sent directly as a quick search
                else:
                    print("🧠 Thinking...")
                    context_snippets = self.memory.search(user_query, limit=3)
                    response = self.brain.generate_response(user_query, context_snippets)
                    print(f"\n🐺 Dire-Wolf:\n{response}")

            except KeyboardInterrupt:
                print("\n🐺 Shutting down cleanly...")
                break
            except Exception as e:
                print(f"❌ Error in main loop: {e}")

if __name__ == "__main__":
    assistant = DireWolf()
    assistant.run()