import os
import chromadb
from chromadb.utils import embedding_functions
from ingest import load_and_chunk_documents

# Define where ChromaDB will save its data on your hard drive
DB_PATH = "./chroma_db"
COLLECTION_NAME = "unofficial_guide_collection"

def build_vector_store():
    # 1. Load the text chunks from our ingestion pipeline
    chunks = load_and_chunk_documents("raw_documents")
    
    if not chunks:
        print(" No chunks found to embed. Check your raw_documents folder.")
        return None

    # 2. Set up ChromaDB's local client (persists data to disk)
    chroma_client = chromadb.PersistentClient(path=DB_PATH)
    
    # 3. Use the local embedding function specified in the project guidelines
    # This model runs locally on your machine—no API keys required
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
    
    # 4. Create (or fetch existing) collection inside ChromaDB
    collection = chroma_client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_func
    )
    
    # 5. Prepare data arrays for bulk insertion into ChromaDB
    documents = []
    metadatas = []
    ids = []
    
    for item in chunks:
        documents.append(item["text"])
        metadatas.append(item["metadata"])
        ids.append(item["metadata"]["chunk_id"])
        
    # 6. Upsert the documents into the vector database
    print(f"\nEmbedding and indexing {len(documents)} chunks into ChromaDB... please wait.")
    collection.upsert(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )
    print(f" Success! Database built and saved locally to '{DB_PATH}'")
    return collection

def query_vector_store(user_query, num_results=3):
    """Retrieves the top closest matches based on semantic meaning."""
    chroma_client = chromadb.PersistentClient(path=DB_PATH)
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
    
    collection = chroma_client.get_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_func
    )
    
    results = collection.query(
        query_texts=[user_query],
        n_results=num_results
    )
    return results

if __name__ == "__main__":
    # Force build the database when running this script directly
    build_vector_store()
    
    # Quick Test: Run a semantic query to verify retrieval works
    print("\n--- 🔍 Running Test Semantic Search ---")
    test_query = "Which property management company should I avoid if I'm worried about mold?"
    print(f"Query: '{test_query}'\n")
    
    matches = query_vector_store(test_query, num_results=2)
    
    for i in range(len(matches['documents'][0])):
        print(f"Match #{i+1} [Source: {matches['metadatas'][0][i]['source']}]")
        print(f"Text snippet: {matches['documents'][0][i]}")
        print("-" * 40)