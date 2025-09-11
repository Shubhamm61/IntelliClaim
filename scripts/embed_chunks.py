import os
import yaml
import json
import faiss
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def embed_chunks():
    config = load_config()

    chunks_dir = os.path.join(config['processed_texts_path'], 'chunks')
    vector_db_dir = config['vector_db_path']
    
    Path(vector_db_dir).mkdir(parents=True, exist_ok=True)
    
    # Load all JSONL chunk files
    chunk_files = [f for f in os.listdir(chunks_dir) if f.endswith('.jsonl')]
    if not chunk_files:
        print("No chunk files found:", chunks_dir)
        return
    
    # Load sentence transformer model once
    model = SentenceTransformer('all-MiniLM-L6-v2')

    embeddings = []
    ids = []
    texts = []
    
    for file_name in chunk_files:
        file_path = os.path.join(chunks_dir, file_name)
        print(f"Processing chunk file: {file_name}")
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                chunk = json.loads(line)
                chunk_id = chunk['id']
                chunk_text = chunk['text']
                
                # Embed chunk text locally
                embedding = model.encode(chunk_text, convert_to_numpy=True)
                
                embeddings.append(embedding)
                ids.append(chunk_id)
                texts.append(chunk_text)
    
    # Convert to numpy array
    embeddings_np = np.vstack(embeddings)
    
    # Create FAISS index
    dimension = embeddings_np.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings_np)
    
    # Save index
    faiss.write_index(index, os.path.join(vector_db_dir, 'index.faiss'))
    
    # Save metadata (ids and texts)
    metadata_path = os.path.join(vector_db_dir, 'metadata.json')
    with open(metadata_path, 'w', encoding='utf-8') as f_meta:
        meta = [{'id': i, 'text': t} for i, t in zip(ids, texts)]
        json.dump(meta, f_meta, indent=2)
    
    print(f"✓ Embedded {len(embeddings)} chunks and saved index & metadata.")

if __name__ == "__main__":
    embed_chunks()
