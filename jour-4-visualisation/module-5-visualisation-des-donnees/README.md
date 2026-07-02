# Module 5 : Visualisation des données

**Durée indicative : 7 heures** · Jour 4 (journée complète)

> Prérequis : Modules 1 à 4. Savoir charger un DataFrame.

## Objectifs

À la fin de ce module, vous saurez :

1. Définir un **besoin de visualisation** à partir d'une question métier et
   d'un public cible.
2. **Choisir le bon graphique** selon le type de données et le message.
3. Produire des graphiques clairs avec **Matplotlib**, **Seaborn** et
   **Plotly**.
4. Appliquer les **principes** d'une dataviz honnête et lisible.
5. Construire un **tableau de bord dynamique** avec **Streamlit**.

## Plan

1. [Pourquoi visualiser ?](#1-pourquoi-visualiser-)
2. [Définir le besoin : message, public, support](#2-définir-le-besoin--message-public-support)
3. [Choisir le bon graphique](#3-choisir-le-bon-graphique)
4. [Types de données et représentations adaptées](#4-types-de-données-et-représentations-adaptées)
5. [Les principes d'une bonne dataviz](#5-les-principes-dune-bonne-dataviz)
6. [La boîte à outils Python](#6-la-boîte-à-outils-python)
7. [Du graphique au tableau de bord (Streamlit)](#7-du-graphique-au-tableau-de-bord-streamlit)
8. [Outils du marché (BI)](#8-outils-du-marché-bi)
9. [Travaux pratiques](#9-travaux-pratiques)
10. [Références](#10-références)

---

## 1. Pourquoi visualiser ?

La visualisation est la **dernière couche** de notre architecture (Module 1) :
celle qui transforme un résultat d'analyse en **décision**. Un tableau de mille
lignes ne se « voit » pas ; un bon graphique se comprend en **trois secondes**.

> 💡 **Le quartet d'Anscombe** : Quatre jeux de données ont **exactement** les
> mêmes statistiques (mêmes moyennes, variances, corrélation, droite de
> régression)… mais des formes radicalement différentes une fois tracés :
> l'un est linéaire, un autre courbe, un autre dominé par un seul point
> aberrant. **Moralité : on ne juge jamais des données sans les voir.** (On le
> vérifiera en TP.)

La visualisation sert à deux moments très différents :

- **Exploration** (pour soi) : comprendre vite, repérer anomalies et tendances.
  Quantité > beauté.
- **Restitution** (pour les autres) : convaincre, faire décider. Clarté >
  exhaustivité.

---

## 2. Définir le besoin : message, public, support

Avant de tracer quoi que ce soit, trois questions :

| Question | Pourquoi c'est décisif |
|----------|------------------------|
| **Quel message ?** | Un graphique = **une** idée. « Le CA mobile dépasse le web depuis mars. » |
| **Pour qui ?** | Un dirigeant veut une tendance en 3 s ; un analyste veut le détail. |
| **Sur quel support ?** | Slide projetée, rapport PDF, dashboard interactif : contraintes différentes. |

> ⚠️ **Attention** : Le piège du débutant : afficher **toutes** les données
> « pour ne rien rater ». Résultat : un graphique illisible qui ne dit rien.
> Une bonne dataviz **enlève** plus qu'elle n'ajoute. Demandez-vous toujours :
> *« quelle est l'unique chose que ce graphique doit faire comprendre ? »*

---

## 3. Choisir le bon graphique

Le bon graphique dépend de la **relation** que vous voulez montrer :

| Vous voulez montrer… | Graphique adapté |
|----------------------|------------------|
| **Comparer** des catégories | barres (*bar chart*) |
| Une **évolution** dans le temps | courbe (*line chart*) |
| Une **distribution** | histogramme, *boxplot*, violon |
| Une **corrélation** entre 2 variables | nuage de points (*scatter*) |
| Une **composition** (parts d'un tout) | barres empilées (mieux que le camembert) |
| Une **proportion** simple (2-3 parts) | camembert (avec parcimonie) |
| Des données **géographiques** | carte (*choropleth*) |
| Une **matrice** de relations | *heatmap* |

```
Comparer        Évoluer         Distribuer       Corréler
 ▆ ▃ ▅ ▂        ╱╲   ╱          ▁▃▆█▆▃▁          · ·· ·
 ▆ ▃ ▅ ▂       ╱  ╲ ╱            histogramme      ·· ··· ·
 barres        courbe                             nuage de points
```

> ⚠️ **Le camembert, à manier avec précaution** : L'œil humain compare mal des
> **angles**. Au-delà de 3 parts, un *bar chart* est presque toujours plus
> lisible. Évitez aussi les camemberts 3D et les effets « explosés ».

---

## 4. Types de données et représentations adaptées

Le type de variable conditionne la représentation :

| Type de donnée | Description | Représentations |
|----------------|-------------|-----------------|
| **Quantitative continue** | nombres (montant, âge) | histogramme, boxplot, courbe, scatter |
| **Quantitative discrète** | comptages | barres |
| **Catégorielle nominale** | sans ordre (ville, canal) | barres, treemap |
| **Catégorielle ordinale** | avec ordre (segment) | barres ordonnées |
| **Temporelle** | dates | courbe, calendrier (*heatmap*) |
| **Géographique** | lat/lon, régions | carte |
| **Relationnelle** | liens entre entités | graphe, réseau |

> 💡 **Croiser deux variables** : *quanti × quanti* → scatter ; *quanti ×
> caté* → boxplot par catégorie ou barres ; *caté × caté* → heatmap de
> comptages ou barres groupées. Mémoriser ces trois cas couvre 80 % des
> besoins.

---

## 5. Les principes d'une bonne dataviz

Quelques règles éprouvées (inspirées de Tufte, Cleveland, few) :

1. **Maximiser le ratio data-encre** (Tufte) : chaque pixel doit porter de
   l'information. Supprimez grilles inutiles, bordures, dégradés décoratifs.
2. **Commencer l'axe des barres à zéro** : sinon on exagère visuellement les
   écarts (manipulation classique).
3. **Trier** les barres par valeur (sauf ordre naturel) : on lit mieux.
4. **Étiqueter** directement plutôt que renvoyer à une légende lointaine.
5. **Couleur = sens**, pas décoration. Une couleur d'accent pour le point
   important, du gris pour le reste.
6. **Penser daltonisme** : ~8 % des hommes. Évitez le rouge/vert seul ;
   utilisez des palettes adaptées (*colorblind-friendly*).
7. **Titre = message**, pas description. « Le mobile a dépassé le web » plutôt
   que « CA par canal ».

> ⚠️ **Mentir avec des graphiques** : Tronquer un axe, choisir une échelle
> trompeuse, cumuler ce qui ne se cumule pas… Les graphiques peuvent mentir
> sans qu'aucun chiffre ne soit faux. L'**honnêteté visuelle** fait partie de
> l'éthique data (cf. Module 1).

> ✅ **À retenir** : Une bonne dataviz n'est pas « jolie », elle est
> **honnête et claire**. Le test : un inconnu comprend-il le message en 5 s,
> sans explication ?

---

## 6. La boîte à outils Python

| Bibliothèque | Niveau | Idéale pour |
|--------------|--------|-------------|
| **Matplotlib** | bas niveau, contrôle total | tout, base de l'écosystème, figures publication |
| **Seaborn** | haut niveau (sur Matplotlib) | statistiques en une ligne (distributions, corrélations) |
| **Plotly** | interactif (web) | graphiques zoomables, dashboards, *hover* |
| **pandas `.plot()`** | raccourci | exploration rapide depuis un DataFrame |

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Seaborn : une distribution en une ligne
sns.histplot(data=orders, x="amount", bins=40)
plt.title("Distribution des montants de commande")
plt.show()

# Plotly : interactif
import plotly.express as px
fig = px.bar(ca_by_channel, x="channel", y="ca",
             title="Le mobile domine le chiffre d'affaires")
fig.show()
```

> 💡 **Lequel choisir ?** : **Seaborn** pour explorer vite et bien, **Plotly**
> pour l'interactif et les dashboards, **Matplotlib** quand vous voulez
> contrôler chaque détail (figure d'un rapport). Les trois cohabitent très bien.

---

## 7. Du graphique au tableau de bord (Streamlit)

Un graphique statique informe ; un **tableau de bord** laisse l'utilisateur
**explorer**. **Streamlit** transforme un script Python en application web
interactive, sans une ligne de HTML/JS.

```python
# fichier dashboard.py : lancer avec : streamlit run dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Tableau de bord e-commerce")

orders = pd.read_parquet("data/orders.parquet")

# Un filtre interactif dans la barre latérale
channel = st.sidebar.multiselect("Canal", orders["channel"].unique(),
                                 default=list(orders["channel"].unique()))
filtered = orders[orders["channel"].isin(channel)]

# Des indicateurs clés (KPI)
col1, col2 = st.columns(2)
col1.metric("Chiffre d'affaires", f"{filtered['amount'].sum():,.0f} €")
col2.metric("Nombre de commandes", f"{len(filtered):,}")

# Un graphique qui réagit aux filtres
ca = filtered.groupby("channel", as_index=False)["amount"].sum()
st.plotly_chart(px.bar(ca, x="channel", y="amount"))
```

Streamlit ré-exécute le script à chaque interaction : on raisonne en **script
linéaire**, pas en callbacks. C'est ce qui le rend si accessible.

> ✅ **À retenir** : Streamlit est l'outil idéal pour **prototyper** un
> dashboard data en Python en quelques heures. Pour un déploiement
> d'entreprise à grande échelle, on se tournera vers des outils BI dédiés
> (§8) ou Dash/Plotly.

---

## 8. Outils du marché (BI)

Au-delà de Python, l'entreprise utilise des outils de **Business
Intelligence** où les métiers construisent leurs tableaux de bord sans coder :

| Outil | Particularité |
|-------|---------------|
| **Tableau** | référence de la dataviz interactive, très puissant |
| **Power BI** | intégré à l'écosystème Microsoft, très répandu |
| **QlikView / Qlik Sense** | moteur associatif, exploration libre |
| **Looker** | BI cloud (Google), modélisation centralisée |
| **Metabase / Superset** | open source, légers, SQL-first |

> 💡 **Code-first vs BI** : Python (Matplotlib/Plotly/Streamlit) offre une
> **flexibilité totale** et s'intègre au pipeline (reproductible, versionné).
> Les outils BI (Tableau, Power BI) offrent **rapidité et autonomie** aux
> métiers. En entreprise, les deux coexistent : Python pour les analyses
> sur mesure et le ML, BI pour le reporting récurrent.

---

## 9. Travaux pratiques

Le dossier [`tps/`](./tps/) contient :

- **TP 1 : Explorer le fil rouge en graphiques** : avec Matplotlib/Seaborn,
  produire histogrammes, barres, courbes temporelles et boxplots sur les
  commandes ; vérifier le quartet d'Anscombe. *(notebook, ~60 min)*
- **TP 2 : Choisir et améliorer un graphique** : à partir de graphiques
  « mauvais » fournis (axe tronqué, camembert à 8 parts, trop de couleurs),
  les corriger selon les principes du cours. *(notebook, ~45 min)*
- **TP 3 : Construire un tableau de bord Streamlit** : assembler KPI, filtres
  et graphiques interactifs sur les données e-commerce, et le lancer en local.
  *(script + notebook, ~75 min)*

---

## 10. Références

- Edward Tufte, *The Visual Display of Quantitative Information* : le classique.
- Claus O. Wilke, *Fundamentals of Data Visualization* (gratuit en ligne).
- Cole Nussbaumer Knaflic, *Storytelling with Data* : orienté restitution.
- [Documentation Seaborn](https://seaborn.pydata.org/) et
  [Plotly Express](https://plotly.com/python/plotly-express/).
- [Documentation Streamlit](https://docs.streamlit.io/).
