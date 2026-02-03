# Exercice 1 — Web Scraping, Analyse & Visualisation (Wikipédia « Le saviez-vous ? »)

## Objectif
Ce projet met en œuvre un pipeline complet de traitement de données à partir des archives annuelles Wikipédia **« Le saviez-vous ? »** :
- récupération des pages (scraping),
- parsing HTML et nettoyage,
- structuration dans un DataFrame `pandas`,
- transformations,
- export CSV,
- statistiques,
- visualisations,
- **bonus** : dashboard interactif Streamlit.

---

## Structure du projet

```
.
├── src/
│   ├── app.py                # Scraping + parsing (2017–2020) + DataFrame + export CSV
│   ├── utils.py              # Fonctions utilitaires (scraping, parsing, nettoyage, format dates)
│   ├── constants.py          # Constantes (URL base archives, headers HTTP)
│   ├── stats.py              # Statistiques sur le CSV exporté
│   ├── visualisation.py      # Graphiques matplotlib (top 20 mots + citations par année)
│   └── streamlit_app.py      # Bonus : application Streamlit
│
├── data/
│   └── Wikiquotes.csv        # Fichier exporté
│
├── requirements.txt          # Dépendances du projet
└── README.md
```

---

## Installation (macOS / Linux)

### 1) Créer et activer un environnement virtuel
Depuis la racine du projet :

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2) Installer les dépendances
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Exécution

### A) Scraping + création du DataFrame + export CSV
Ce script parse automatiquement les pages d’archives **2017 à 2020**, normalise les dates au format `DD-MM-YYYY`, applique les transformations (recréation `year`/`month` à partir de `date`) puis exporte dans `data/Wikiquotes.csv`.

```bash
python src/app.py
```

À la fin, le fichier suivant doit exister :
```
data/Wikiquotes.csv
```

---

### B) Statistiques
Ce script recharge le CSV sauvegardé et répond aux questions de la partie **_Statistics_** (champs vides, année max/min, quote la plus longue/courte, occurrences, etc.).

```bash
python src/stats.py
```

---

### C) Visualisations
Ce script recharge le CSV et génère deux graphiques :
1) **Top 20 des mots les plus fréquents** (avec nettoyage de texte)
2) **Nombre de citations par année**

```bash
python src/visualisation.py
```

---

## Bonus — Streamlit
L’application Streamlit permet de :
- visualiser le DataFrame,
- filtrer par année / mois,
- afficher les deux graphiques de manière interactive.

Lancement :
```bash
streamlit run src/streamlit_app.py
```

---

## Notes d’implémentation (choix techniques)
- Les archives annuelles suivent une URL régulière :  
  `.../Archives/<année>`  
  Le scraping navigue donc automatiquement vers la bonne page selon l’année demandée.
- La date est d’abord isolée depuis le bloc `<small>` (ex : `... du 30 décembre 2016 à ...`) puis convertie avec `dateparser`.
- La citation (quote) est nettoyée en supprimant les blocs non pertinents (`figure`, `dl`, `small`, etc.) avant extraction du texte.

---

## Livrable principal
- `data/Wikiquotes.csv` (séparateur `;`, sans index)
- Scripts `src/app.py`, `src/stats.py`, `src/visualisation.py`
- Bonus : `src/streamlit_app.py`
