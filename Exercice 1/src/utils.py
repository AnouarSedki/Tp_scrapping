import requests
import pandas as pd
from bs4 import BeautifulSoup
import dateparser

def recuperer_soupe(url, entetes):
    reponse = requests.get(url, headers=entetes)
    reponse.encoding = reponse.apparent_encoding
    if reponse.status_code != 200:
        return None
    return BeautifulSoup(reponse.text, "html.parser")

def recuperer_contenu_principal(soupe):
    if soupe is None:
        return None

    zone_contenu = soupe.find("div", id="mw-content-text")
    if zone_contenu is None:
        return None

    zone_parser = zone_contenu.find("div", class_="mw-parser-output")
    return zone_parser if zone_parser else zone_contenu

def nettoyer_texte(texte):
    return " ".join(texte.split())

def extraire_date_depuis_small(li_tag):
    small = li_tag.find("small")
    if small is None:
        return None

    brut = small.get_text(" ", strip=True)

    if " du " in brut:
        partie = brut.split(" du ", 1)[1]
    else:
        partie = brut

    if " à " in partie:
        partie = partie.split(" à ", 1)[0]

    return partie.strip() if partie else None

def extraire_quote_propre(li_tag):
    copie = BeautifulSoup(str(li_tag), "html.parser")

    for tag in copie.find_all(["figure", "dl", "small", "sup", "table"]):
        tag.decompose()

    return nettoyer_texte(copie.get_text(" ", strip=True))

def extraire_infos_quote(li_tag):
    date_texte = extraire_date_depuis_small(li_tag)

    annee = None
    date_formatee = None

    if date_texte:
        dt = dateparser.parse(date_texte, languages=["fr"])
        if dt:
            annee = str(dt.year)
            date_formatee = dt.strftime("%d-%m-%Y")

    quote = extraire_quote_propre(li_tag)

    return {
        "year": annee,
        "date": date_formatee,
        "quote": quote
    }

def construire_url_annee(url_base, annee):
    return f"{url_base}/{annee}"

def recuperer_quotes_pour_annee(url_base, entetes, annee):
    url_annee = construire_url_annee(url_base, annee)

    soupe = recuperer_soupe(url_annee, entetes)
    contenu_principal = recuperer_contenu_principal(soupe)

    quotes = []

    if contenu_principal is None:
        return quotes

    tous_les_li = contenu_principal.find_all("li")

    for li in tous_les_li:
        infos = extraire_infos_quote(li)

        if infos["year"] == str(annee) and infos["quote"]:
            quotes.append(infos)

    return quotes

def recuperer_quotes_intervalle(url_base, entetes, annee_debut, annee_fin):
    toutes_les_quotes = []

    for annee in range(annee_debut, annee_fin + 1):
        quotes_annee = recuperer_quotes_pour_annee(url_base, entetes, annee)
        toutes_les_quotes.extend(quotes_annee)

    return toutes_les_quotes

def creer_dataframe_quotes():
    return pd.DataFrame(columns=["year", "date", "quote"])
