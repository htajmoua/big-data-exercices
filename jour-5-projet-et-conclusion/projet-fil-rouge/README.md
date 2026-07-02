# Projet fil rouge : De la donnée brute à la décision

**Durée indicative : 6 heures** · Jour 5, plage 0h00 → 6h00

Ce projet **assemble tout ce que vous avez appris** en un pipeline complet, sur
les données e-commerce du fil rouge. Vous jouez successivement les rôles de
data engineer, data scientist et data analyst.

> Travail individuel ou en binôme. Un notebook guidé est fourni dans
> [`tps/`](./tps/) : `enonce.ipynb` (à compléter) et `solution.ipynb`
> (référence formateur).

## Objectif

Construire, de bout en bout, un **pipeline décisionnel** qui répond à une
question métier concrète :

> *« Quels clients risquent de partir, combien de chiffre d'affaires
> représentent-ils, et comment le présenter au comité de direction ? »*

## Les 5 étapes (une par couche d'architecture)

```
1. INGESTION    →  2. STOCKAGE   →  3. ETL/SQL    →  4. ML        →  5. DASHBOARD
   charger les       convertir       nettoyer,        segmenter +      KPI + graphes
   4 fichiers        en Parquet      joindre,         scorer les       interactifs
   bruts                             agréger (RFM)    clients          (Streamlit)
```

### Étape 1 : Ingestion (Module 1 & 3)

- Charger `customers`, `products`, `orders`, `web_events`.
- Diagnostiquer le **volume**, la **variété**, la **véracité** (valeurs
  manquantes).

### Étape 2 : Stockage (Module 2 & 3)

- Convertir les données brutes en **Parquet**.
- Mesurer le gain de taille vs CSV.

### Étape 3 : ETL & SQL (Module 3)

- Nettoyer les `amount` manquants (recalculer `quantity × unit_price`).
- Joindre commandes + clients + produits.
- Avec **DuckDB**, calculer en SQL les indicateurs **RFM** par client
  (Récence, Fréquence, Montant).

### Étape 4 : Machine learning (Module 4)

- **Clustering** : segmenter les clients (k-means sur features RFM
  standardisées).
- **Classification** : prédire les clients VIP / à risque, évaluer
  (précision, rappel, matrice de confusion).
- Identifier les **features** les plus importantes.

### Étape 5 : Restitution (Module 5)

- Construire un **tableau de bord Streamlit** : KPI (CA, nb clients, taux de
  VIP), segments visualisés, filtres interactifs.
- Rédiger **3 recommandations** métier issues de l'analyse.

## Livrables

1. Un **notebook** complet et commenté (étapes 1 à 4).
2. Un **`dashboard.py`** Streamlit fonctionnel (étape 5).
3. Une **synthèse** de 5 lignes : que recommandez-vous au comité de direction ?

## Critères de réussite

- [ ] Le pipeline tourne **de bout en bout** sans erreur.
- [ ] Les valeurs manquantes sont **traitées explicitement**.
- [ ] Les données sont stockées en **Parquet**.
- [ ] Le modèle est **évalué** avec la bonne métrique (pas l'accuracy seule).
- [ ] Le dashboard est **lisible** et porte un **message** clair.
- [ ] Les recommandations sont **actionnables** et fondées sur les données.

## Pour aller plus loin (bonus)

- Refaire l'étape ETL/ML en **Spark / Spark MLlib** (passage à l'échelle).
- Brancher l'ingestion sur **Kafka** (Docker) pour un flux temps réel.
- Ajouter une page « streaming » au dashboard (événements en direct).

> 💡 **Conseil** : Ne cherchez pas la perfection à chaque étape : faites
> d'abord tourner **le pipeline complet en version simple**, puis améliorez.
> C'est exactement la démarche en entreprise : *livrer de la valeur tôt, itérer
> ensuite.*
