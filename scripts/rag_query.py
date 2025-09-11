import os
import json
import yaml
import faiss
import numpy as np
import requests
from sentence_transformers import SentenceTransformer
from openai import OpenAI

def load_config():
    """Loads the configuration from a YAML file."""
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found at {config_path}")
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def load_faiss_index(vector_db_path):
    """Loads the FAISS index and its metadata."""
    index_path = os.path.join(vector_db_path, 'index.faiss')
    metadata_path = os.path.join(vector_db_path, 'metadata.json')
    
    if not os.path.exists(index_path) or not os.path.exists(metadata_path):
        raise FileNotFoundError(f"FAISS index or metadata not found at {vector_db_path}")

    index = faiss.read_index(index_path)
    with open(metadata_path, 'r', encoding='utf-8') as f_meta:
        metadata = json.load(f_meta)
    return index, metadata

def embed_query(query, model):
    """Embeds a text query using a SentenceTransformer model."""
    return model.encode(query, convert_to_numpy=True)

def retrieve_top_k(index, metadata, query_embedding, k=5):
    """Performs a similarity search and retrieves the top-k results."""
    D, I = index.search(np.array([query_embedding]), k)
    results = []
    for idx in I[0]:
        if idx < len(metadata):
            results.append(metadata[idx])
    return results

def generate_answer_openai(question, context, openai_api_key):
    """
    Generates an answer using the OpenAI Chat Completions API.
    """
    try:
        client = OpenAI(api_key=openai_api_key)
        
        messages = [
            {"role": "system", "content": "You are a helpful insurance assistant. Based on the provided policy text, answer the user's question. Be concise and accurate."},
            {"role": "user", "content": f"Policy text: {context}\n\nQuestion: {question}"}
        ]

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.2,
            max_tokens=512,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"OpenAI API Error: {e}"

def main():
    """Main function to run the RAG query process."""
    try:
        config = load_config()
        vector_db_path = config['vector_db_path']
        openai_api_key = config.get('openai_api_key')
        
        if not openai_api_key:
            print("Error: OpenAI API key not found in config.yaml.")
            return

        index, metadata = load_faiss_index(vector_db_path)
        model = SentenceTransformer('all-MiniLM-L6-v2')
        
        question = input("Enter your question about your insurance policy:\n")
        
        query_embedding = embed_query(question, model)
        top_chunks = retrieve_top_k(index, metadata, query_embedding, k=5)
        context_text = "\n\n".join([chunk['text'] for chunk in top_chunks])
        
        answer = generate_answer_openai(question, context_text, openai_api_key)
        
        print("\nGenerated Answer:\n", answer)
        print("\nSources:")
        for i, chunk in enumerate(top_chunks, 1):
            snippet = chunk['text'][:200].replace('\n', ' ')
            print(f"{i}. ({chunk['id']}) {snippet}...")

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()



