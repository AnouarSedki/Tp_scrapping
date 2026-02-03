import pandas as pd
import os

chemin_fichier = os.path.join("data", "Wikiquotes.csv")

dataframe_quotes = pd.read_csv(
    chemin_fichier,
    sep=";"
)

print("Aperçu du DataFrame")
print(dataframe_quotes.head())
print()

# 1) lignes avec champs vides
lignes_vides = dataframe_quotes.isna().any(axis=1)
nombre_lignes_vides = lignes_vides.sum()

print("1) Lignes avec au moins un champ vide :", nombre_lignes_vides)
print()

# 2) année avec le plus de quotes
quotes_par_annee = dataframe_quotes.groupby("year").size()

annee_max = quotes_par_annee.idxmax()
nb_max = quotes_par_annee.max()

print("2) Année avec le plus de quotes :", annee_max, "-", nb_max)
print()

# 3) année avec le moins de quotes
annee_min = quotes_par_annee.idxmin()
nb_min = quotes_par_annee.min()

print("3) Année avec le moins de quotes :", annee_min, "-", nb_min)
print()

# 4) quote la plus longue
dataframe_quotes["longueur"] = dataframe_quotes["quote"].str.len()

index_plus_longue = dataframe_quotes["longueur"].idxmax()
quote_plus_longue = dataframe_quotes.loc[index_plus_longue, "quote"]

print("4) Quote la plus longue (nb caractères =", dataframe_quotes.loc[index_plus_longue, "longueur"], ")")
print(quote_plus_longue)
print()

# 5) quote la plus courte
index_plus_courte = dataframe_quotes["longueur"].idxmin()
quote_plus_courte = dataframe_quotes.loc[index_plus_courte, "quote"]

print("5) Quote la plus courte (nb caractères =", dataframe_quotes.loc[index_plus_courte, "longueur"], ")")
print(quote_plus_courte)
print()

# 6) quotes contenant 'Victor Hugo'
masque_hugo = dataframe_quotes["quote"].str.contains("Victor Hugo", case=False, na=False)
nb_hugo = masque_hugo.sum()

print("6) Nombre de quotes contenant 'Victor Hugo' :", nb_hugo)
print()

# 7) quote parlant de Pokémon
masque_pokemon = dataframe_quotes["quote"].str.contains("pokémon", case=False, na=False)
quotes_pokemon = dataframe_quotes.loc[masque_pokemon, "quote"]

print("7) Quote(s) parlant de Pokémon :")
for q in quotes_pokemon:
    print("-", q)
