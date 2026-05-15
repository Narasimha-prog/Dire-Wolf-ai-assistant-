import ollama
from config import settings

class Brain:
    """
    The Reasoning Engine for Dire-Wolf.
    Handles communication with local LLM weights (Ollama).
    """
    def __init__(self):
        # Grabbing shared config (Singleton)
        self.model = settings.LLM_MODEL
        self.temperature = settings.TEMPERATURE
        
        # This is the "Personality" or "System Prompt" of your assistant
        self.system_instructions = (
            "You are Dire-Wolf, a specialized AI for Software Engineering and "
            "Ubuntu System Administration. Use the provided code context to answer "
            "precisely. If code is provided, analyze it like a Senior Developer."
        )

    def generate_response(self, user_input: str, context_snippets: list):
        """
        Takes the raw query and the retrieved code snippets to form an answer.
        """
        # Format the context snippets into a single readable block for the LLM
        context_text = "\n\n".join(context_snippets) if context_snippets else "No local code context found."

        # Building the prompt structure
        full_prompt = f"""
        CONTEXT FROM YOUR FILES:
        {context_text}
        
        USER QUESTION:
        {user_input}
        """

        try:
            # Calling the local Ollama API
            response = ollama.chat(
                model=self.model,
                messages=[
                    {'role': 'system', 'content': self.system_instructions},
                    {'role': 'user', 'content': full_prompt}
                ],
                options={
                    'temperature': self.temperature,
                    'num_ctx': settings.CONTEXT_WINDOW # High context for big Java files
                }
            )
            return response['message']['content']
            
        except Exception as e:
            return f"❌ Brain Error: I couldn't reach the Ollama service. Details: {e}"
