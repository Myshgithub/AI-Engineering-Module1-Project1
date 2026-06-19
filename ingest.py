import os
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_and_chunk_documents(docs_directory):
    # 1. Initialize our text splitter based on our planning.md specs
    # Chunk size: 400 characters, Overlap: 80 characters
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=80,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )
    
    all_chunks = []
    
    # 2. Loop through all files in the raw_documents directory
    print(f"Reading files from: {docs_directory}...")
    for filename in sorted(os.listdir(docs_directory)):
        if filename.endswith(".txt"):
            file_path = os.path.join(docs_directory, filename)
            
            with open(file_path, "r", encoding="utf-8") as f:
                raw_text = f.read()
            
            # 3. Create chunks from the raw text
            chunks = text_splitter.split_text(raw_text)
            
            # 4. Package each chunk with its source metadata for attribution later
            for i, chunk_text in enumerate(chunks):
                chunk_data = {
                    "text": chunk_text,
                    "metadata": {
                        "source": filename,
                        "chunk_id": f"{filename}_chunk_{i}"
                    }
                }
                all_chunks.append(chunk_data)
                
            print(f" Processed {filename} -> Created {len(chunks)} chunks.")
            
    return all_chunks

if __name__ == "__main__":
    # Test the pipeline locally
    DOCS_DIR = "raw_documents"
    
    if not os.path.exists(DOCS_DIR):
        print(f"Error: The directory '{DOCS_DIR}' does not exist. Please create it first.")
    else:
        processed_chunks = load_and_chunk_documents(DOCS_DIR)
        print(f"\n🎉 Pipeline Complete! Total chunks generated: {len(processed_chunks)}")
        
        # Print a sample chunk to inspect the data structure
        if processed_chunks:
            print("\n--- Sample Chunk Preview ---")
            print(f"Source Document: {processed_chunks[0]['metadata']['source']}")
            print(f"Text Content:\n{processed_chunks[0]['text']}")
            print("----------------------------")