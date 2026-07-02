# Big Data : méthodes et solutions pratiques pour l'analyse des données

Formation de **5 jours / 35 heures**, niveau débutant, destinée aux profils
data (analystes, statisticiens, développeurs, chefs de projet, consultants
BI) souhaitant comprendre l'écosystème Big Data et **passer de la donnée
brute à la décision stratégique**.

L'originalité de ce support : tout est **exécutable en local** sur un simple
ordinateur portable. Les grands outils du marché (Hadoop, Spark, Hive, Kafka,
NiFi…) sont d'abord expliqués avec des schémas et des analogies, puis mis en
pratique avec des équivalents légers (PySpark en mode local, DuckDB, pandas)
et : pour qui veut aller plus loin : de **vrais services lancés via Docker
Compose** (Kafka, Spark, MinIO/HDFS).

## Objectifs pédagogiques

À l'issue de la formation, les participants seront capables de :

- **Comprendre** les concepts fondamentaux du Big Data (les « V », cas
  d'usage, enjeux métier et réglementaires) et savoir quand une approche Big
  Data est justifiée.
- **Cartographier** l'écosystème technologique : Hadoop, HDFS, MapReduce,
  Spark, NoSQL, les distributions et les outils data scientist.
- **Manipuler** des données massives : stockage distribué, requêtes type SQL
  (Hive/DuckDB), traitements ETL et flux de données en streaming (Kafka).
- **Déployer** des modèles d'analyse statistique et de machine learning
  (régression, classification, clustering) avec Python et scikit-learn.
- **Restituer** les résultats via des visualisations et des tableaux de bord
  dynamiques.
- **Mener** un projet « fil rouge » de bout en bout, de la donnée brute au
  tableau de bord décisionnel.

## Prérequis

- Bases en **bases de données relationnelles** (notion de table, de requête
  SQL simple).
- Notions de **statistiques** (moyenne, écart-type, corrélation).
- Bases d'un **langage de programmation** ; les exemples sont en **Python**.
  Une connaissance préalable de Python aide mais n'est pas indispensable : les
  notebooks sont progressifs et commentés.
- Aucune connaissance préalable de Hadoop, Spark ou du machine learning n'est
  requise.

Un script de vérification d'environnement est fourni : voir
[`check_env.py`](./check_env.py).

## Programme

### En amont : [**Module 0** : Introduction & accueil](./module-0-introduction/)

À parcourir **avant le jour 1** : sommaire détaillé, horaires, prérequis
techniques et matériels, installation de l'environnement, prise en main de
Jupyter.

### Jour 1 : Fondamentaux & stockage (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00–0h30 | Accueil & setup | Vérification environnement, tour de table |
| 0h30–3h30 | [**Module 1** : Fondamentaux du Big Data](./jour-1-fondamentaux-stockage/module-1-fondamentaux-big-data/) | Définitions, les « V », marché, ROI, RGPD, architecture type |
| 3h30–7h00 | [**Module 2** : Stocker la donnée massive](./jour-1-fondamentaux-stockage/module-2-stockage/) | HDFS, formats de fichiers (Parquet), import, NoSQL & CAP, distributions & cloud |

### Jour 2 : Traiter & faire circuler la donnée (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00–7h00 | [**Module 3** : Traiter & faire circuler la donnée](./jour-2-traitement/module-3-traitement/) | Data locality, MapReduce & YARN, Spark, requêtes SQL (Hive/DuckDB), Pig, ETL, streaming (Kafka) |

### Jour 3 : Méthodes d'analyse & machine learning (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00–7h00 | [**Module 4** : Analyse & machine learning](./jour-3-analyse-machine-learning/module-4-analyse-et-machine-learning/) | Préparation des données, feature engineering, régression, classification, clustering, ensemble learning, ML distribué (Spark MLlib) |

### Jour 4 : Visualisation des données (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00–7h00 | [**Module 5** : Visualisation des données](./jour-4-visualisation/module-5-visualisation-des-donnees/) | Principes de la dataviz, choix des graphiques, Matplotlib/Seaborn/Plotly, tableaux de bord dynamiques (Streamlit) |

### Jour 5 : Projet fil rouge & conclusion (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00–6h00 | **Projet fil rouge** | Pipeline complet : ingestion → stockage → traitement → ML → tableau de bord |
| 6h00–7h00 | [**Module 6** : Conclusion](./jour-5-projet-et-conclusion/module-6-conclusion/) | Bonnes pratiques, pièges, bibliographie, pour aller plus loin |

## Organisation du dépôt

```
big-data/
├── README.md                  ← vous êtes ici
├── environment.yml            ← environnement Conda recommandé
├── requirements.txt           ← alternative pip
├── check_env.py               ← script de vérification
├── data/                      ← jeux de données partagés
├── docker/                    ← docker-compose pour les TPs « réels » (optionnels)
├── module-0-introduction/
├── jour-1-fondamentaux-stockage/
│   ├── module-1-fondamentaux-big-data/
│   │   ├── README.md          ← cours complet
│   │   └── tps/               ← un sous-dossier par TP
│   └── module-2-stockage/
├── jour-2-traitement/
├── jour-3-analyse-machine-learning/
├── jour-4-visualisation/
├── jour-5-projet-et-conclusion/
└── slides/                    ← supports de présentation HTML
```

Chaque module contient :

- un **`README.md`** qui constitue un support de cours autonome (théorie,
  exemples commentés, intuitions, analogies, références) ;
- un dossier **`tps/`** avec un sous-dossier par travail pratique. Chaque TP
  est composé d'un **`enonce.ipynb`** (à compléter par l'apprenant) et d'un
  **`solution.ipynb`** (correction commentée pour le formateur).

## Installation

### Option recommandée : Conda

```bash
conda env create -f environment.yml
conda activate big-data-course
python check_env.py
```

### Option alternative : pip + venv

```bash
python -m venv .venv
source .venv/bin/activate          # ou .venv\Scripts\activate sous Windows
pip install -r requirements.txt
python check_env.py
```

### Lancer Jupyter

```bash
jupyter lab    # ou jupyter notebook
```

### Docker (TPs « réels » optionnels)

Certains TPs proposent une variante avec de vrais services distribués
(Kafka, Spark, MinIO). Elle nécessite **Docker** et **Docker Compose** :

```bash
cd docker
docker compose up -d        # démarre les services
docker compose down         # les arrête
```

Ces TPs sont **optionnels** : la version locale en Python suffit pour suivre
toute la formation.

## Données

Le dossier [`data/`](./data/) contient les jeux de données partagés. Les jeux
plus volumineux sont soit générés à la volée par un script
(`data/generate_data.py`), soit téléchargés par les notebooks via
`sklearn.datasets` ou des URLs publiques.

## Conventions

- **Langue** : tout le contenu didactique est en français. Les identifiants
  de code (variables, fonctions) sont en anglais par convention.
- **Style de code** : PEP 8, type hints quand cela aide la lecture.
- **Reproductibilité** : les graines aléatoires (`random_state=0`,
  `numpy.random.seed(0)`) sont fixées dans les notebooks.

## Méthodes pédagogiques

- Cours magistral court (≈ 30 % du temps) suivi de mise en pratique guidée.
- Alternance théorie / pratique avec des TPs progressifs, chaque TP
  introduisant un concept supplémentaire.
- Projet fil rouge de fin de formation pour consolider l'ensemble des acquis.
- Évaluation continue par les exercices et un quiz récapitulatif en fin de
  chaque journée.

## Licence et crédits

Support de formation rédigé sur mesure d'après le programme **Profind : Big
Data : méthodes et solutions pratiques pour l'analyse des données**.
