"""Tableau de bord e-commerce — version SOLUTION.

Lancer depuis la racine du dépôt avec :

    streamlit run jour-4-visualisation/module-5-visualisation-des-donnees/tps/tp3-dashboard-streamlit/dashboard.py

Le script est ré-exécuté à chaque interaction (clic, filtre) : on raisonne en
script linéaire, du haut vers le bas. Les filtres de la barre latérale
recalculent les KPI et les graphiques Plotly.
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# --- Localisation des données --------------------------------------------
def find_repo_root(start=None):
    start = start or Path.cwd()
    for p in [start, *start.parents]:
        if (p / "data" / "generate_data.py").exists():
            return p
    # Repli : on remonte depuis l'emplacement du script.
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / "data" / "generate_data.py").exists():
            return p
    raise FileNotFoundError(
        "Génère les données : python data/generate_data.py (depuis la racine)"
    )


ROOT = find_repo_root()
DATA = ROOT / "data"


# --- Chargement des données (mis en cache pour la rapidité) ---------------
@st.cache_data
def load_orders():
    """Charge les commandes, nettoie les montants manquants, parse les dates.

    On privilégie le fichier Parquet s'il existe (plus rapide), sinon le CSV.
    """
    parquet = DATA / "orders.parquet"
    if parquet.exists():
        orders = pd.read_parquet(parquet)
    else:
        orders = pd.read_csv(DATA / "orders.csv")

    products = pd.read_csv(DATA / "products.csv")
    orders = orders.merge(
        products[["product_id", "product_name", "unit_price", "category"]],
        on="product_id",
        how="left",
    )
    # Montants manquants recalculés = quantité × prix unitaire.
    orders["amount"] = orders["amount"].fillna(
        orders["quantity"] * orders["unit_price"]
    )
    orders["order_ts"] = pd.to_datetime(orders["order_ts"])
    return orders


orders = load_orders()

# --- En-tête --------------------------------------------------------------
st.set_page_config(page_title="Dashboard e-commerce", layout="wide")
st.title("Tableau de bord e-commerce")
st.caption("Données du fil rouge de la formation — filtres dans la barre latérale.")

# --- Filtres dans la barre latérale --------------------------------------
st.sidebar.header("Filtres")

canaux = sorted(orders["channel"].unique())
canaux_choisis = st.sidebar.multiselect(
    "Canal", options=canaux, default=canaux
)

date_min = orders["order_ts"].min().date()
date_max = orders["order_ts"].max().date()
periode = st.sidebar.date_input(
    "Période",
    value=(date_min, date_max),
    min_value=date_min,
    max_value=date_max,
)

# date_input peut renvoyer une seule date tant que l'intervalle n'est pas complet.
if isinstance(periode, (list, tuple)) and len(periode) == 2:
    debut, fin = periode
else:
    debut, fin = date_min, date_max

# --- Application des filtres ----------------------------------------------
masque = (
    orders["channel"].isin(canaux_choisis)
    & (orders["order_ts"].dt.date >= debut)
    & (orders["order_ts"].dt.date <= fin)
)
filtre = orders[masque]

if filtre.empty:
    st.warning("Aucune commande pour ces filtres. Élargissez la sélection.")
    st.stop()

# --- KPI (indicateurs clés) -----------------------------------------------
ca_total = filtre["amount"].sum()
nb_commandes = len(filtre)
panier_moyen = ca_total / nb_commandes

col1, col2, col3 = st.columns(3)
col1.metric("Chiffre d'affaires", f"{ca_total:,.0f} €")
col2.metric("Nombre de commandes", f"{nb_commandes:,}")
col3.metric("Panier moyen", f"{panier_moyen:,.2f} €")

st.divider()

# --- Graphiques Plotly réactifs -------------------------------------------
g1, g2 = st.columns(2)

# CA par canal (barres triées).
with g1:
    ca_canal = (
        filtre.groupby("channel", as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
    )
    fig_canal = px.bar(
        ca_canal,
        x="channel",
        y="amount",
        title="Chiffre d'affaires par canal",
        labels={"channel": "Canal", "amount": "CA (€)"},
        color_discrete_sequence=["#4C72B0"],
    )
    st.plotly_chart(fig_canal, use_container_width=True)

# CA mensuel (courbe).
with g2:
    ca_mensuel = (
        filtre.set_index("order_ts")["amount"].resample("ME").sum().reset_index()
    )
    fig_mois = px.line(
        ca_mensuel,
        x="order_ts",
        y="amount",
        markers=True,
        title="Chiffre d'affaires mensuel",
        labels={"order_ts": "Mois", "amount": "CA (€)"},
        color_discrete_sequence=["#4C72B0"],
    )
    st.plotly_chart(fig_mois, use_container_width=True)

# Top 10 des produits par CA (barres horizontales).
top_produits = (
    filtre.groupby("product_name", as_index=False)["amount"]
    .sum()
    .sort_values("amount", ascending=False)
    .head(10)
    .sort_values("amount")  # croissant pour barh -> plus grand en haut
)
fig_top = px.bar(
    top_produits,
    x="amount",
    y="product_name",
    orientation="h",
    title="Top 10 des produits par chiffre d'affaires",
    labels={"product_name": "Produit", "amount": "CA (€)"},
    color_discrete_sequence=["#4C72B0"],
)
st.plotly_chart(fig_top, use_container_width=True)

# --- Données brutes (repliable) -------------------------------------------
with st.expander("Voir les commandes filtrées"):
    st.dataframe(filtre.head(200), use_container_width=True)
