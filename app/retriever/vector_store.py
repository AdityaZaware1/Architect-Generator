import os
from langchain_community.vectorstores import Chroma

from langchain_community.embeddings import HuggingFaceEmbeddings


PERSIST_DIR = "db"

def get_embeddings():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def create_vector_store(text: str):

    embeddings = get_embeddings()

    if os.path.exists(PERSIST_DIR):
        print("📂 Loading existing vector DB...")
        vectordb = Chroma(
            persist_directory=PERSIST_DIR,
            embedding_function=embeddings
        )
        return vectordb

    # ❗ First time → create DB
    print("🆕 Creating new vector DB...")

    docs = [text[i:i+500] for i in range(0, len(text), 500)]

    vectordb = Chroma.from_texts(
        texts=docs,
        embedding=embedding,
        persist_directory=PERSIST_DIR
    )

    vectordb.persist()  # 💾 Save to disk
    return vectordb


def retrieve_context(vectordb, query: str, k: int = 3) -> str:
    results = vectordb.similarity_search(query, k=k)
    return "\n".join([doc.page_content for doc in results])