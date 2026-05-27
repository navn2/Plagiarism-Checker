from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the model
model = SentenceTransformer('paraphrase-MiniLM-L6-v2')

def check_plagiarism(text1, text2):
    embeddings = model.encode([text1, text2])
    similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    return similarity * 100  # Return as percentage


import os
import textract
import fitz  # PyMuPDF
from docx import Document

def extract_text(path):
    ext = os.path.splitext(path)[1].lower()
    try:
        if ext == '.txt':
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        elif ext == '.docx':
            doc = Document(path)
            return '\n'.join([para.text for para in doc.paragraphs])
        elif ext == '.doc':
            return textract.process(path).decode('utf-8')
        elif ext == '.pdf':
            text = ''
            with fitz.open(path) as pdf:
                for page in pdf:
                    text += page.get_text()
            return text
        else:
            return ""  # Unsupported file format
    except Exception as e:
        print(f"[ERROR] Couldn't read file {path}: {e}")
        return ""  # Always return empty string if anything fails
