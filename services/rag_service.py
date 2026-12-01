import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

DB_FAISS_PATH = "vectorstore/db_faiss"

class RAGService:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name='sentence-transformers/all-MiniLM-L6-v2',
            model_kwargs={'device': 'cpu'}
        )
        if os.path.exists(DB_FAISS_PATH):
            self.db = FAISS.load_local(
                DB_FAISS_PATH, 
                self.embeddings, 
                allow_dangerous_deserialization=True
            )
        else:
            self.db = None

    def search_legal_context(self, query, k=4):
        """Search for relevant legal clauses in the vector database."""
        if self.db:
            docs = self.db.similarity_search(query, k=k)
            return "\n\n".join([doc.page_content for doc in docs])
        return "No legal database found. Indexing might be required."

    def process_case_documents(self, documents_text):
        """Create a temporary vector store for specific case evidence."""
        if not documents_text:
            return
        
        # Create a session-specific vector store in memory
        self.case_db = FAISS.from_texts(
            documents_text, 
            self.embeddings
        )

    def search_case_context(self, query, k=3):
        """Search specifically within the uploaded case documents."""
        if hasattr(self, 'case_db') and self.case_db:
            docs = self.case_db.similarity_search(query, k=k)
            return "\n\n".join([doc.page_content for doc in docs])
        return ""
