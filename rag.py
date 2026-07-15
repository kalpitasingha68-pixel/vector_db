import os
from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if GOOGLE_API_KEY is None:
    raise ValueError("GOOGLE_API_KEY not found in .env")

print("Loading Embedding Model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Loading Vector Database...")

db = FAISS.load_local(
    "vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

print("Vector Database Loaded Successfully!")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3,
)


def ask_financial_advisor(question):

    docs = db.similarity_search(question, k=4)

    if len(docs) == 0:
        return "No relevant information found in the uploaded financial documents."

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are an expert AI Financial Advisor.

Use ONLY the information provided in the context.

Context:
{context}

Question:
{question}

Provide the answer in the following format:

## Financial Explanation
Explain clearly.

## Investment Recommendation
Give suitable investment suggestions.

## Risk Analysis
Mention all possible risks.

## Key Takeaways
Provide 4-5 bullet points.

If the answer is not available in the documents,
reply:
"I couldn't find this information in the uploaded documents."
"""

    response = llm.invoke(prompt)

    return response.content