import os
import PyPDF2
import yaml
from pathlib import Path

def load_config():
    """Load configuration from config.yaml"""
    # Look for config.yaml in the parent directory (project root)
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def extract_text_from_pdf(pdf_path):
    """Extract text from a single PDF file"""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            for page_num, page in enumerate(pdf_reader.pages):
                try:
                    page_text = page.extract_text()
                    text += f"\n--- Page {page_num + 1} ---\n"
                    text += page_text
                except Exception as e:
                    print(f"Error extracting page {page_num + 1} from {pdf_path}: {e}")
                    continue
            
            return text
    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")
        return None

def extract_all_pdfs():
    """Extract text from all PDFs in raw_pdfs directory"""
    config = load_config()
    raw_pdfs_path = config['raw_pdfs_path']
    processed_texts_path = config['processed_texts_path']
    
    # Create processed_texts directory if it doesn't exist
    Path(processed_texts_path).mkdir(parents=True, exist_ok=True)
    
    # Get all PDF files
    pdf_files = [f for f in os.listdir(raw_pdfs_path) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print("No PDF files found in", raw_pdfs_path)
        return
    
    print(f"Found {len(pdf_files)} PDF files to process...")
    
    for pdf_file in pdf_files:
        pdf_path = os.path.join(raw_pdfs_path, pdf_file)
        print(f"Processing: {pdf_file}")
        
        # Extract text
        text = extract_text_from_pdf(pdf_path)
        
        if text:
            # Save extracted text
            text_filename = pdf_file.replace('.pdf', '.txt')
            text_path = os.path.join(processed_texts_path, text_filename)
            
            with open(text_path, 'w', encoding='utf-8') as text_file:
                text_file.write(text)
            
            print(f"✓ Extracted text saved to: {text_filename}")
        else:
            print(f"✗ Failed to extract text from: {pdf_file}")

if __name__ == "__main__":
    extract_all_pdfs()
