from .memory import Memory
from .brain import Brain

# Initializing your workspace components
memory = Memory()
brain = Brain()

def ask_question(question: str):
    # 1. Search the VectorDB for the top 5 relevant code snippets
    results = memory.collection.query(
        query_texts=[question],
        n_results=5
    )
    
    # 2. Extract the snippets safely into a list of strings
    context_snippets = []
    if results and 'documents' in results and results['documents']:
        if len(results['documents'][0]) > 0:
            context_snippets = results['documents'][0]
    
    # 3. FIXED CALL: Pass BOTH required positional arguments into your Brain class!
    # No need to build full_prompt here anymore—Brain does it for you.
    response = brain.generate_response(
        user_input=question, 
        context_snippets=context_snippets
    )
    
    return response