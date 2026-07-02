"""Tableau de bord e-commerce — SQUELETTE à compléter.

Lancer depuis la racine du dépôt avec :

    streamlit run jour-4-visualisation/module-5-visualisation-des-donnees/tps/tp3-dashboard-streamlit/dashboard_enonce.py

Complétez les `# TODO`. Streamlit ré-exécute le script du haut vers le bas à
chaque interaction : raisonnez en script linéaire. Reportez-vous au notebook
`solution.ipynb` (ou au cours, §7) pour les explications.
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# --- Localisation des données (fournie) ----------------------------------
def find_repo_root(start=None):
    start = start or Path.cwd()
    for p in [start, *start.parents]:
        if (p / "data" / "generate_data.py").exists():
            return p
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / "data" / "generate_data.py").exists():
            return p
    raise FileNotFoundError(
        "Génère les données : python data/generate_data.py (depuis la racine)"
    )


ROOT = find_repo_root()
DATA = ROOT / "data"


# --- Chargement des données ----------------------------------------------
@st.cache_data
def load_orders():
    # TODO : charger orders (parquet si présent, sinon CSV) et products,
    #        joindre pour récupérer product_name / unit_price / category,
    #        recalculer les montants manquants (quantity * unit_price),
    #        convertir order_ts en datetime, puis renvoyer le DataFrame.
    raise NotImplementedError("À compléter : load_orders")


orders = load_orders()

# --- En-tête --------------------------------------------------------------
st.set_page_config(page_title="Dashboard e-commerce", layout="wide")
st.title("Tableau de bord e-commerce")

# --- Filtres dans la barre latérale --------------------------------------
# TODO : un multiselect "Canal" (st.sidebar.multiselect) sur orders["channel"]
# TODO : un sélecteur de période (st.sidebar.date_input) entre la date min et max
canaux_choisis = []  # à remplacer
debut = orders["order_ts"].min().date()  # à remplacer
fin = orders["order_ts"].max().date()    # à remplacer

# --- Application des filtres ----------------------------------------------
# TODO : construire le masque (canal dans la sélection ET date dans la période)
#        puis filtre = orders[masque]
filtre = orders  # à remplacer

# --- KPI (indicateurs clés) -----------------------------------------------
# TODO : calculer ca_total, nb_commandes, panier_moyen
# TODO : 3 colonnes st.columns(3) + st.metric pour chaque KPI

# --- Graphiques Plotly réactifs -------------------------------------------
# TODO : CA par canal -> px.bar (barres triées), st.plotly_chart
# TODO : CA mensuel -> resample("ME") + px.line
# TODO : Top 10 produits par CA -> px.bar horizontal
