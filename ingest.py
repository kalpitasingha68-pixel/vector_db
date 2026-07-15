from langchain_community.vectorstores import FAISS
from utils.loader import load_pdfs
from utils.splitter import split_documents
from utils.embeddings import embeddings

print("Loading PDFs...")

documents = load_pdfs()

print("Splitting Documents...")

chunks = split_documents(documents)

print("Creating Vector Database...")

db = FAISS.from_documents(chunks, embeddings)

db.save_local("vector_db")

print("Vector Database Created Successfully!")