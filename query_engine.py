import os
from groq import Groq
from vector_store import query_vector_store

def run_rag_query(user_question):
    # 1. Initialize the Groq client
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        return "X Error: GROQ_API_KEY environment variable not set. Please set it before running."
        
    client = Groq(api_key=api_key)
    
    # 2. Retrieve the top 3 most relevant context chunks from ChromaDB
    retrieval_results = query_vector_store(user_question, num_results=3)
    
    raw_documents = retrieval_results.get('documents', [[]])[0]
    raw_metadatas = retrieval_results.get('metadatas', [[]])[0]
    
    if not raw_documents:
        return "I could not find any relevant student documents to answer your question."
        
    # 3. Format the retrieved text segments into a single context string for the prompt
    context_str = ""
    sources_found = set()
    
    for i, (text, meta) in enumerate(zip(raw_documents, raw_metadatas)):
        source_file = meta.get('source', 'Unknown Doc')
        sources_found.add(source_file)
        context_str += f"--- CONTEXT BLOCK #{i+1} (Source: {source_file}) ---\n{text}\n\n"
        
    # 4. Construct the strict System Prompt to enforce grounding constraints
    system_prompt = (
        "You are 'The Unofficial Guide' AI assistant, an expert on student-generated knowledge for off-campus housing.\n"
        "Your job is to answer the user's question using ONLY the provided context blocks below.\n"
        "CRITICAL RULES:\n"
        "1. Do NOT rely on your general pre-trained knowledge. If the answer cannot be explicitly found within the context blocks, "
        "state exactly: 'I cannot find an answer to this in the student-generated knowledge base.'\n"
        "2. You must maintain perfect factual adherence to the text. Do not extrapolate or assume.\n"
        "3. At the very end of your response, provide a clean 'Sources Used' section listing the source filenames."
    )
    
    user_prompt = f"CONTEXT BLOCKS:\n{context_str}\n\nUSER QUESTION: {user_question}"
    
    # 5. Execute the inference call to Llama-3.3-70b-versatile via Groq
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.0  # Set to 0 to minimize creativity and maximize precision
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"X Groq API Inference Error: {str(e)}"

if __name__ == "__main__":
    print("Welcome to The Unofficial Guide RAG CLI Interface!")
    print("Type 'exit' or 'quit' to stop.\n")
    
    while True:
        query = input("\n Ask a question: ")
        if query.strip().lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
            
        if not query.strip():
            continue
            
        print("\n Fetching knowledge chunks and generating grounded response...")
        response = run_rag_query(query)
        print("\n================ SYSTEM RESPONSE ================")
        print(response)
        print("=================================================")