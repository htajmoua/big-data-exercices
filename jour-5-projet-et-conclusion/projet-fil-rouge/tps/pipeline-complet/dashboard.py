"""Tableau de bord e-commerce — projet fil rouge (étape 5).

Lancer avec :  streamlit run dashboard.py

Le tableau de bord lit le fichier ``rfm_segments.parquet`` produit par le
notebook (étapes 3 et 4 du pipeline). Il affiche :

- des KPI (chiffre d'affaires, nombre de clients, taux de VIP) ;
- la répartition des clients par segment marketing (issu du clustering) ;
- un nuage de points Récence × Montant coloré par segment ;
- des filtres interactifs dans la barre latérale.

Si le fichier n'existe pas encore, exécutez d'abord le notebook
``solution.ipynb`` (ou ``enonce.ipynb``), qui le génère dans ``out/``.
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# --- Localisation du fichier de données --------------------------------------
# Le notebook écrit ses sorties dans un dossier ``out/`` local au TP.
HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "out" / "rfm_segments.parquet"

st.set_page_config(page_title="Pilotage clients e-commerce", layout="wide")
st.title("Pilotage clients e-commerce — projet fil rouge")

if not DATA_FILE.exists():
    st.error(
        "Fichier introuvable : out/rfm_segments.parquet.\n\n"
        "Exécutez d'abord le notebook (solution.ipynb) pour générer les données."
    )
    st.stop()

# --- Chargement des données --------------------------------------------------
@st.cache_data
def load_data(path):
    """Charge le tableau RFM + segments. Mis en cache pour éviter de relire."""
    return pd.read_parquet(path)


df = load_data(DATA_FILE)

# --- Filtres interactifs (barre latérale) ------------------------------------
st.sidebar.header("Filtres")

segments = sorted(df["segment_nom"].unique())
segments_choisis = st.sidebar.multiselect(
    "Segment marketing", segments, default=segments
)

villes = sorted(df["city"].dropna().unique())
villes_choisies = st.sidebar.multiselect("Ville", villes, default=villes)

vip_only = st.sidebar.checkbox("Clients VIP uniquement", value=False)

# Application des filtres.
masque = (
    df["segment_nom"].isin(segments_choisis)
    & df["city"].isin(villes_choisies)
)
if vip_only:
    masque = masque & (df["is_vip"] == 1)

filtre = df[masque]

# --- KPI ---------------------------------------------------------------------
st.subheader("Indicateurs clés")
col1, col2, col3 = st.columns(3)
col1.metric("Chiffre d'affaires", f"{filtre['montant'].sum():,.0f} €")
col2.metric("Nombre de clients", f"{len(filtre):,}")
taux_vip = 100 * filtre["is_vip"].mean() if len(filtre) else 0
col3.metric("Taux de VIP", f"{taux_vip:.1f} %")

if filtre.empty:
    st.warning("Aucun client ne correspond aux filtres sélectionnés.")
    st.stop()

# --- Répartition par segment -------------------------------------------------
st.subheader("Répartition des clients par segment")
par_segment = (
    filtre.groupby("segment_nom", as_index=False)
    .agg(nb_clients=("customer_id", "count"), ca=("montant", "sum"))
    .sort_values("ca", ascending=False)
)
fig_bar = px.bar(
    par_segment,
    x="segment_nom",
    y="ca",
    text="nb_clients",
    labels={"segment_nom": "Segment", "ca": "Chiffre d'affaires (€)"},
    title="Le chiffre d'affaires se concentre sur quelques segments",
)
st.plotly_chart(fig_bar, use_container_width=True)

# --- Nuage Récence × Montant -------------------------------------------------
st.subheader("Carte des clients : récence vs montant")
fig_scatter = px.scatter(
    filtre,
    x="recence",
    y="montant",
    color="segment_nom",
    size="frequence",
    hover_data=["customer_id", "city"],
    labels={
        "recence": "Récence (jours depuis le dernier achat)",
        "montant": "Montant total dépensé (€)",
        "segment_nom": "Segment",
    },
    title="Les meilleurs clients : récents (à gauche) et dépensiers (en haut)",
)
st.plotly_chart(fig_scatter, use_container_width=True)

# --- Table détaillée ---------------------------------------------------------
with st.expander("Voir le détail des clients filtrés"):
    st.dataframe(
        filtre[
            ["customer_id", "city", "recence", "frequence",
             "montant", "segment_nom", "is_vip"]
        ].sort_values("montant", ascending=False),
        use_container_width=True,
    )
