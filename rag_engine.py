import os
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = "sections_data"
DB_FAISS_PATH = "vectorstore/db_faiss"

def create_vector_db():
    print(f"Scanning files in {DATA_PATH}...")
    documents = []
    
    for filename in os.listdir(DATA_PATH):
        if filename.endswith(".pdf"):
            file_path = os.path.join(DATA_PATH, filename)
            print(f"Loading {filename}...")
            try:
                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())
            except Exception as e:
                print(f"Skipping {filename} due to error: {e}")

    if not documents:
        print("No documents were loaded. Check your data path and PDF files.")
        return

    print(f"Loaded {len(documents)} total pages.")

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000,
                                                   chunk_overlap=100)
    texts = text_splitter.split_documents(documents)
    print(f"Split into {len(texts)} chunks.")

    print("Initializing embeddings (this may take a moment)...")
    embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2',
                                       model_kwargs={'device': 'cpu'})

    print("Creating FAISS index...")
    db = FAISS.from_documents(texts, embeddings)
    db.save_local(DB_FAISS_PATH)
    print(f"Vector database saved to {DB_FAISS_PATH}")

def load_vector_db():
    embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2',
                                       model_kwargs={'device': 'cpu'})
    db = FAISS.load_local(DB_FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
    return db

if __name__ == "__main__":
    if not os.path.exists(DB_FAISS_PATH):
        os.makedirs(os.path.dirname(DB_FAISS_PATH), exist_ok=True)
        create_vector_db()
    else:
        print("Vector database already exists.")
