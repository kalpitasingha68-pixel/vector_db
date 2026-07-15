import os

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

PDF_FOLDER = "data"
VECTOR_DB = "vector_db"

print("Loading PDFs...")

loader = PyPDFDirectoryLoader(PDF_FOLDER)
documents = loader.load()

print(f"Loaded {len(documents)} pages.")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")

print("Loading HuggingFace Embedding Model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Creating FAISS vector database...")

db = FAISS.from_documents(chunks, embeddings)

os.makedirs(VECTOR_DB, exist_ok=True)

db.save_local(VECTOR_DB)

print("======================================")
print("Vector Database Created Successfully!")
print("Files created:")
print("vector_db/index.faiss")
print("vector_db/index.pkl")
print("======================================")