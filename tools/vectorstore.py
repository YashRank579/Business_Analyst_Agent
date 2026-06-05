"""
ChromaDB vector store with HuggingFace embeddings.
Used to store research documents and retrieve relevant context for report generation.
"""

import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from config.settings import EMBEDDING_MODEL, CHROMA_PERSIST_DIR


def get_embeddings() -> HuggingFaceEmbeddings:
    """Create HuggingFace embedding model instance."""
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def get_or_create_vectorstore(collection_name: str = "research_docs") -> Chroma:
    """
    Get or create a ChromaDB vector store.
    Creates the persist directory if it doesn't exist.
    """
    os.makedirs(CHROMA_PERSIST_DIR, exist_ok=True)

    return Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_PERSIST_DIR,
    )


def store_research_documents(
    documents: list[str],
    metadatas: list[dict] | None = None,
    collection_name: str = "research_docs",
) -> Chroma:
    """
    Store a list of text documents into ChromaDB.

    Args:
        documents: List of text strings to store.
        metadatas: Optional list of metadata dicts (one per document).
        collection_name: Name of the Chroma collection.

    Returns:
        The Chroma vector store instance.
    """
    if not documents:
        return get_or_create_vectorstore(collection_name)

    # Wrap raw strings into LangChain Document objects
    docs = []
    for i, text in enumerate(documents):
        meta = metadatas[i] if metadatas and i < len(metadatas) else {}
        docs.append(Document(page_content=text, metadata=meta))

    vectorstore = get_or_create_vectorstore(collection_name)
    vectorstore.add_documents(docs)
    return vectorstore


def retrieve_relevant_context(
    query: str,
    collection_name: str = "research_docs",
    k: int = 5,
) -> str:
    """
    Retrieve the top-k most relevant documents for a query.
    Returns them as a single concatenated string for LLM context.
    """
    try:
        vectorstore = get_or_create_vectorstore(collection_name)
        results = vectorstore.similarity_search(query, k=k)
        if not results:
            return ""
        return "\n\n---\n\n".join(doc.page_content for doc in results)
    except Exception as e:
        print(f"[VectorStore Retrieval Error] {e}")
        return ""
