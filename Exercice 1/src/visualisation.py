import pandas as pd
import matplotlib.pyplot as plt
import os
import re
from collections import Counter

chemin_fichier = os.path.join("data", "Wikiquotes.csv")

dataframe_quotes = pd.read_csv(
    chemin_fichier,
    sep=";"
)

# ---------- 1) TOP 20 DES MOTS LES PLUS FREQUENTS ----------

stopwords = {
    "le", "la", "les", "de", "des", "du", "un", "une", "et", "en", "à", "au",
    "aux", "pour", "par", "que", "qui", "dans", "sur", "plus", "ne", "pas",
    "est", "sont", "être", "a", "ont", "avec", "ce", "cette", "ces", "il",
    "elle", "ils", "elles", "se", "sa", "son", "ses", "leurs", "leur"
}

texte_complet = " ".join(dataframe_quotes["quote"].dropna().astype(str))
texte_complet = texte_complet.lower()

mots = re.findall(r"\b[a-zà-ÿ\-]{3,}\b", texte_complet)

mots_filtres = [
    mot for mot in mots
    if mot not in stopwords
]

frequences = Counter(mots_filtres)
top_20 = frequences.most_common(20)

mots_top = [mot for mot, _ in top_20]
valeurs_top = [nb for _, nb in top_20]

plt.figure(figsize=(10, 6))
plt.barh(mots_top[::-1], valeurs_top[::-1])
plt.title("Top 20 des mots les plus fréquents")
plt.xlabel("Fréquence")
plt.ylabel("Mots")
plt.tight_layout()
plt.show()

# ---------- 2) NOMBRE DE CITATIONS PAR ANNEE ----------

citations_par_annee = dataframe_quotes.groupby("year").size()

plt.figure(figsize=(8, 5))
citations_par_annee.plot(kind="bar")
plt.title("Nombre de citations par année")
plt.xlabel("Année")
plt.ylabel("Nombre de citations")
plt.tight_layout()
plt.show()
