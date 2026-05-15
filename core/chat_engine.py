def ask_question(question: str):
    # 1. Search the VectorDB for the top 3-5 relevant code snippets
    results = memory.collection.query(
        query_texts=[question],
        n_results=5
    )
    
    # 2. Combine the snippets into a single "Context" block
    context = "\n".join(results['documents'][0])
    
    # 3. Create the final prompt for the AI
    full_prompt = f"""
    You are an expert Java Developer. Use the following code snippets to answer the question.
    
    CODE CONTEXT:
    {context}
    
    QUESTION:
    {question}
    """
    
    # 4. Call your AI model (Ollama/Groq/OpenAI) with this prompt
    response = call_llm(full_prompt)
    return response
