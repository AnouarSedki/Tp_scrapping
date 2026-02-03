import re
import streamlit as st

from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.chat_models import ChatOllama

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.chains import create_history_aware_retriever, create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain

from constants import (
    c_MODEL_EMBEDDING_NAME,
    c_MODEL_LLM_NAME,
    c_PROMPT,
    c_RANKING,
    c_SIMILARITY,
    c_CHUNK_SIZE,
    c_CHUNK_OVERLAP,
)


# -----------------------------
# Helpers
# -----------------------------

def _build_llm():
    """
    LLM local via Ollama (no API key needed).
    Requires: Ollama running + model pulled.
    """
    return ChatOllama(
        model=c_MODEL_LLM_NAME,
        temperature=0.2,
    )


def clean_response(text: str) -> str:
    """
    Some local models output <think> ... </think> blocks.
    This removes them.
    """
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()


# -----------------------------
# Vector store
# -----------------------------

def get_vector_store_from_website(website_url: str):
    """
    1) Load web page
    2) Split into chunks
    3) Embed chunks
    4) Store in Chroma (in-memory)
    """
    loader = WebBaseLoader(website_url)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=c_CHUNK_SIZE,
        chunk_overlap=c_CHUNK_OVERLAP,
    )
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(model_name=c_MODEL_EMBEDDING_NAME)

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="rag_tp_web",
    )
    return vectorstore


# -----------------------------
# Retriever chain (history-aware)
# -----------------------------

def get_context_retriever_chain(vectorstore):
    """
    Reformulate question using history -> retrieve relevant chunks.
    """
    llm = _build_llm()

    retriever = vectorstore.as_retriever(
        search_type=c_SIMILARITY,
        search_kwargs={"k": c_RANKING},
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", c_PROMPT),
        MessagesPlaceholder(variable_name="chat_history"),
        ("user", "{input}"),
    ])

    return create_history_aware_retriever(llm, retriever, prompt)


# -----------------------------
# RAG chain
# -----------------------------

def get_conversation_rag_chain(retriever_chain):
    """
    Combine retriever + answer generation.
    """
    llm = _build_llm()

    answer_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Tu es un assistant. Réponds en français en utilisant uniquement le contexte fourni.\n\n"
            "Contexte:\n{context}\n\n"
            "Si l'information n'est pas dans le contexte, dis clairement que tu ne peux pas répondre."
        ),
        MessagesPlaceholder(variable_name="chat_history"),
        ("user", "{input}"),
    ])

    doc_chain = create_stuff_documents_chain(llm, answer_prompt)
    return create_retrieval_chain(retriever_chain, doc_chain)


# -----------------------------
# Public function called by app
# -----------------------------

def get_response(user_query: str) -> str:
    """
    Uses st.session_state.vector_store and st.session_state.chat_history.
    """
    if "vector_store" not in st.session_state or st.session_state.vector_store is None:
        return "Vector store non initialisé. Entrez une URL valide puis cliquez sur 'Indexer' dans la sidebar."

    retriever_chain = get_context_retriever_chain(st.session_state.vector_store)
    rag_chain = get_conversation_rag_chain(retriever_chain)

    result = rag_chain.invoke({
        "chat_history": st.session_state.chat_history,
        "input": user_query,
    })

    return clean_response(result.get("answer", ""))
