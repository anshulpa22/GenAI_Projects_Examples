# To store the data and then retrieve the top k

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from typing import List


# Create FAISS index from the given texts, when dat is passed it creates the vector and stores it

def create_faiss_index(texts: List[str]):
    embeddings = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-mpnet-base-v2")
    return FAISS.from_texts(texts, embeddings)


# To retrieve the top k similar texts from the index

def retrieve_relevant_docs(vector_store: FAISS, query: str, k: int = 4):
    return vector_store.similarity_search(query, k = k)
