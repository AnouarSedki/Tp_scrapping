# TP – Retrieval-Augmented Generation (RAG)
**Web Scraping · Vector Store · LLM local (Ollama)**

Ce projet implémente une application complète de **Retrieval-Augmented Generation (RAG)** :
1. Chargement et parsing du contenu d’un site web
2. Découpage du texte en segments (chunks)
3. Vectorisation via des embeddings
4. Stockage dans une base vectorielle (Chroma)
5. Génération de réponses contextualisées via un **LLM local** (Ollama)

L’application est fournie sous forme d’une interface **Streamlit**.

---

## 1. Prérequis

- **Python ≥ 3.10** (recommandé : 3.11 ou 3.12)
- **Ollama** (LLM local)  
  👉 https://ollama.com

Vérification :
```bash
python --version
ollama --version
```

---

## 2. Structure du projet

```text
.
├── src/
│   ├── app.py          # Application Streamlit (point d’entrée)
│   ├── utils.py        # Pipeline RAG (scraping, vector store, retrieval, génération)
│   └── constants.py    # Paramètres globaux (LLM, chunking, RAG)
├── data/               # (optionnel)
├── requirements.txt
└── README.md
```

---

## 3. Nettoyage et recréation de l’environnement (recommandé)

### macOS / Linux

```bash
deactivate 2>/dev/null || true
rm -rf venv
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
```

### Windows (PowerShell)

```powershell
deactivate
rmdir /s /q venv
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
```

---

## 4. Installation des dépendances

Les dépendances sont **figées** pour garantir la reproductibilité.

```bash
python -m pip install -r requirements.txt
```

### Vérification rapide

```bash
python -c "import streamlit, chromadb, sentence_transformers, langchain; print('OK')"
```

---

## 5. Lancement d’un modèle LLM local (Ollama)

### 5.1 Télécharger un modèle

Exemple avec LLaMA 3.1 :

```bash
ollama pull llama3.1
```

### 5.2 Lancer le modèle

```bash
ollama run llama3.1
```

> ⚠️ Ollama doit rester actif pendant l’utilisation de l’application.

---

## 6. Lancer l’application RAG

Depuis la racine du projet (venv activé) :

```bash
python -m streamlit run src/app.py
```

---

## 7. Changer de modèle LLM (Ollama)

Dans `src/constants.py` :

```python
c_MODEL_LLM_NAME = "llama3.1"
```

---

## 8. Paramètres RAG configurables

```python
c_RANKING = 5
c_CHUNK_SIZE = 1000
c_CHUNK_OVERLAP = 200
```

---

## 9. Conclusion

Implémentation complète et fonctionnelle d’un système **RAG** avec LLM local, conforme à un **TP de niveau Master (M1)**.
