import os
import yaml
import json
from pathlib import Path
from langchain.text_splitter import RecursiveCharacterTextSplitter

def load_config():
    """Load configuration from config.yaml"""
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def chunk_text():
    config = load_config()
    processed_texts_path = config['processed_texts_path']
    chunk_size = config.get('chunk_size', 500)
    chunk_overlap = config.get('chunk_overlap', 50)
    
    # Create an output directory for chunk files
    output_dir = os.path.join(processed_texts_path, 'chunks')
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Initialize text splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    
    # Process each text file
    text_files = [f for f in os.listdir(processed_texts_path) if f.lower().endswith('.txt')]
    if not text_files:
        print("No text files found in", processed_texts_path)
        return
    
    for text_file in text_files:
        file_path = os.path.join(processed_texts_path, text_file)
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split into chunks
        chunks = splitter.split_text(content)
        base_name = text_file.replace('.txt', '')
        output_path = os.path.join(output_dir, f"{base_name}_chunks.jsonl")
        
        # Write chunks to JSONL
        with open(output_path, 'w', encoding='utf-8') as out_f:
            for i, chunk in enumerate(chunks):
                record = {
                    "id": f"{base_name}_chunk_{i}",
                    "text": chunk
                }
                out_f.write(json.dumps(record) + "\n")
        
        print(f"✓ Created {len(chunks)} chunks for {text_file} -> {output_path}")

if __name__ == "__main__":
    chunk_text()
