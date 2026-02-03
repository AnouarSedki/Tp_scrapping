import streamlit as st

from utils import get_vector_store_from_website, get_response

st.set_page_config(page_title="TP RAG - Web", page_icon="🔎", layout="wide")
st.title("🔎 TP RAG — Web Scraping → Vector Store → Chat (Ollama)")

# -----------------------------
# Session state initialization
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []  # list of ("user"/"assistant", text)

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "website_url" not in st.session_state:
    st.session_state.website_url = ""


# -----------------------------
# Sidebar: indexing
# -----------------------------
with st.sidebar:
    st.header("⚙️ Indexation du site")
    website_url = st.text_input("URL du site à indexer", value=st.session_state.website_url)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Indexer"):
            if not website_url.strip():
                st.error("Merci de renseigner une URL.")
            else:
                st.session_state.website_url = website_url.strip()
                with st.spinner("Indexation en cours..."):
                    st.session_state.vector_store = get_vector_store_from_website(st.session_state.website_url)
                st.success("Indexation terminée ✅")

    with col2:
        if st.button("Reset"):
            st.session_state.vector_store = None
            st.session_state.chat_history = []
            st.session_state.website_url = ""
            st.success("Réinitialisé ✅")

    st.divider()
    st.caption("💡 Assure-toi qu’Ollama tourne et que le modèle est installé : `ollama run llama3.1`")


# -----------------------------
# Main chat UI
# -----------------------------
for role, content in st.session_state.chat_history:
    with st.chat_message(role):
        st.write(content)

user_query = st.chat_input("Pose ta question sur le site indexé…")

if user_query:
    st.session_state.chat_history.append(("user", user_query))
    with st.chat_message("user"):
        st.write(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Je réfléchis..."):
            answer = get_response(user_query)
            st.write(answer)

    st.session_state.chat_history.append(("assistant", answer))
