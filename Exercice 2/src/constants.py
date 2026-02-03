# -----------------------------
# Embeddings + LLM configuration
# -----------------------------

# Embeddings (HuggingFace)
c_MODEL_EMBEDDING_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# LLM local via Ollama
# Must match: `ollama list` output (MODEL column)
c_MODEL_LLM_NAME = "llama3.1"

# RAG parameters
c_RANKING = 5
c_SIMILARITY = "similarity"

c_CHUNK_SIZE = 1000
c_CHUNK_OVERLAP = 200

# Prompt used to reformulate query with chat history
c_PROMPT = (
    "À partir de la conversation ci-dessus, reformule la question de l'utilisateur en une requête de recherche "
    "courte et précise, qui permettra de retrouver les passages pertinents dans le site web."
)
