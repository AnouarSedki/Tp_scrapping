import os
import re
from collections import Counter

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Wikiquotes", layout="wide")

chemin_fichier = os.path.join("data", "Wikiquotes.csv")

st.title("Wikiquotes — Archives Wikipédia")

if not os.path.exists(chemin_fichier):
    st.error("Fichier introuvable : data/Wikiquotes.csv")
    st.stop()

dataframe_quotes = pd.read_csv(chemin_fichier, sep=";")

# --- FORCER LES TYPES (très important pour que le filtre marche partout)
if "year" in dataframe_quotes.columns:
    dataframe_quotes["year"] = pd.to_numeric(dataframe_quotes["year"], errors="coerce").astype("Int64")
if "month" in dataframe_quotes.columns:
    dataframe_quotes["month"] = pd.to_numeric(dataframe_quotes["month"], errors="coerce").astype("Int64")

st.subheader("Aperçu des données (brut)")
st.dataframe(dataframe_quotes, use_container_width=True)

st.divider()

# =========================
# FILTRES (cascading)
# =========================
st.subheader("Filtres")

annees = sorted(dataframe_quotes["year"].dropna().unique().tolist())
annee_selectionnee = st.selectbox("Année", ["Toutes"] + annees)

df_inter = dataframe_quotes.copy()
if annee_selectionnee != "Toutes":
    # annee_selectionnee est déjà un int (Int64), mais on sécurise
    df_inter = df_inter[df_inter["year"] == int(annee_selectionnee)]

mois_disponibles = []
if "month" in df_inter.columns:
    mois_disponibles = sorted(df_inter["month"].dropna().unique().tolist())

mois_selectionne = st.selectbox("Mois", ["Tous"] + mois_disponibles) if mois_disponibles else "Tous"

df_filtre = df_inter.copy()
if mois_selectionne != "Tous" and "month" in df_filtre.columns:
    df_filtre = df_filtre[df_filtre["month"] == int(mois_selectionne)]

st.write("Nombre de lignes après filtres :", len(df_filtre))
st.dataframe(df_filtre, use_container_width=True)

st.divider()

# =========================
# METRICS (sur df_filtre)
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Nombre de citations (filtré)", int(len(df_filtre)))

with col2:
    nb_vides = int(df_filtre.isna().any(axis=1).sum())
    st.metric("Lignes avec champ vide (filtré)", nb_vides)

with col3:
    nb_annees = int(df_filtre["year"].nunique(dropna=True)) if "year" in df_filtre.columns else 0
    st.metric("Nombre d'années (filtré)", nb_annees)

st.divider()

# =========================
# TOP 20 MOTS (sur df_filtre)
# =========================
stopwords = {
    "le", "la", "les", "de", "des", "du", "un", "une", "et", "en", "à", "au",
    "aux", "pour", "par", "que", "qui", "dans", "sur", "plus", "ne", "pas",
    "est", "sont", "être", "a", "ont", "avec", "ce", "cette", "ces", "il",
    "elle", "ils", "elles", "se", "sa", "son", "ses", "leurs", "leur"
}

st.subheader("Top 20 mots les plus fréquents (filtré)")

# IMPORTANT : tout est calculé à partir de df_filtre
texte_complet = " ".join(df_filtre["quote"].dropna().astype(str)).lower()

mots = re.findall(r"\b[a-zà-ÿ\-]{3,}\b", texte_complet)
mots_filtres = [m for m in mots if m not in stopwords]

frequences = Counter(mots_filtres)
top_20 = frequences.most_common(20)

# Petit affichage de debug utile (tu peux le supprimer après)
st.caption(f"DEBUG Top20 -> nb mots après filtre: {len(mots_filtres)} | nb uniques: {len(frequences)}")

if not top_20:
    st.info("Aucun mot à afficher pour ce filtre.")
else:
    mots_top = [mot for mot, _ in top_20]
    valeurs_top = [nb for _, nb in top_20]

    # IMPORTANT : subplots + clear_figure évite de garder un plot ancien
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    ax1.barh(mots_top[::-1], valeurs_top[::-1])
    ax1.set_title("Top 20 des mots (filtré)")
    ax1.set_xlabel("Fréquence")
    ax1.set_ylabel("Mots")
    fig1.tight_layout()

    st.pyplot(fig1, clear_figure=True)

st.divider()

# =========================
# CITATIONS PAR ANNÉE
# =========================
st.subheader("Nombre de citations par année (selon le filtre année)")

# Ici on prend df_inter (filtré par année seulement) :
# - si "Toutes" => df_inter == tout le dataset (graph global)
# - si une année => un seul bar (logique)
citations_par_annee = df_inter.groupby("year").size()

fig2, ax2 = plt.subplots(figsize=(8, 5))
citations_par_annee.plot(kind="bar", ax=ax2)
ax2.set_title("Citations par année")
ax2.set_xlabel("Année")
ax2.set_ylabel("Nombre")
fig2.tight_layout()

st.pyplot(fig2, clear_figure=True)

