from constants import url_archives_base, entetes_http
from utils import recuperer_quotes_intervalle, creer_dataframe_quotes
import pandas as pd
import os

annee_debut = 2017
annee_fin = 2020

quotes = recuperer_quotes_intervalle(
    url_archives_base,
    entetes_http,
    annee_debut,
    annee_fin
)

dataframe_quotes = creer_dataframe_quotes()

for q in quotes:
    dataframe_quotes.loc[len(dataframe_quotes)] = [
        q["year"],
        q["date"],
        q["quote"]
    ]

dataframe_quotes = dataframe_quotes.drop(columns=["year"])

dataframe_quotes["date"] = pd.to_datetime(
    dataframe_quotes["date"],
    format="%d-%m-%Y",
    errors="coerce"
)

dataframe_quotes["year"] = dataframe_quotes["date"].dt.year
dataframe_quotes["month"] = dataframe_quotes["date"].dt.month

chemin_fichier = os.path.join("data", "Wikiquotes.csv")

dataframe_quotes.to_csv(
    chemin_fichier,
    sep=";",
    index=False
)

print("Fichier exporté :", chemin_fichier)
print("Nombre de lignes :", len(dataframe_quotes))
