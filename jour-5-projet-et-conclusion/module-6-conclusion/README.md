# Module 6 : Conclusion, bonnes pratiques & ouverture

**Durée indicative : 1 heure** · Jour 5, plage 6h00 → 7h00 (après le projet)

> Ce module clôt la formation : synthèse, pièges à éviter, bonnes pratiques,
> et pistes pour continuer à progresser.

## Plan

1. [Le chemin parcouru](#1-le-chemin-parcouru)
2. [Les 10 bonnes pratiques à retenir](#2-les-10-bonnes-pratiques-à-retenir)
3. [Les pièges classiques à éviter](#3-les-pièges-classiques-à-éviter)
4. [Comment choisir sa stack ?](#4-comment-choisir-sa-stack-)
5. [Tendances et pour aller plus loin](#5-tendances-et-pour-aller-plus-loin)
6. [Bibliographie](#6-bibliographie)

---

## 1. Le chemin parcouru

En cinq jours, vous avez parcouru **toute la chaîne de valeur de la donnée** :

```
Jour 1  Fondamentaux + écosystème  →  COMPRENDRE le paysage Big Data
Jour 2  Gestion des données        →  STOCKER, requêter, ingérer (ETL, streaming)
Jour 3  Analyse & ML               →  MODÉLISER (régression, classification, clustering)
Jour 4  Visualisation              →  RESTITUER (graphiques, dashboards)
Jour 5  Projet fil rouge           →  ASSEMBLER tout en un pipeline décisionnel
```

Vous êtes désormais capable de **lire une architecture Big Data**, de **dialoguer**
avec des data engineers et data scientists, et de **mettre la main à la pâte**
sur chaque couche avec des outils standards.

> ✅ **Le message central de la formation** : La technologie n'est qu'un moyen.
> L'objectif reste constant : **passer de la donnée brute à la décision**. On
> commence toujours par la **question métier**, jamais par l'outil.

---

## 2. Les 10 bonnes pratiques à retenir

1. **Commencer par la question métier**, pas par la techno.
2. **Commencer simple, distribuer ensuite** : `pandas`/DuckDB avant Spark,
   Spark avant un cluster. La complexité a un coût.
3. **Le format compte** : Parquet par défaut en analytique, pas CSV.
4. **Nettoyer sérieusement** : 80 % du travail, 100 % de la fiabilité.
5. **Versionner** code *et* données (git, DVC) ; tout doit être reproductible.
6. **Éviter la fuite de données** : préparer après le découpage train/test.
7. **Choisir la bonne métrique** : pas l'accuracy sur données déséquilibrées.
8. **Visualiser honnêtement** : axe à zéro, un message par graphique.
9. **Respecter le RGPD** dès la conception (*privacy by design*).
10. **Documenter** : un pipeline non documenté est un pipeline mort.

---

## 3. Les pièges classiques à éviter

| Piège | Symptôme | Remède |
|-------|----------|--------|
| **Big Data washing** | un cluster pour 2 Go de données | rester sur une seule machine |
| **Garbage in, garbage out** | super modèle, données sales | investir dans l'ETL |
| **Sur-apprentissage** | 99 % sur train, médiocre en prod | validation croisée, simplicité |
| **Fuite de données** | scores parfaits trop beaux | pipeline + découpage propre |
| **Métrique trompeuse** | accuracy élevée, modèle inutile | précision/rappel, matrice de confusion |
| **Dashboard fourre-tout** | 30 graphiques, aucun message | une idée par vue |
| **Effet tunnel techno** | 6 mois de plomberie, 0 décision | livrer de la valeur tôt et souvent |

---

## 4. Comment choisir sa stack ?

Un arbre de décision simplifié :

```
Mes données tiennent-elles en RAM (< ~16 Go) ?
├── OUI → pandas / DuckDB / scikit-learn        (90 % des cas !)
└── NON → ont-elles besoin de temps réel ?
          ├── OUI → Kafka + Spark Structured Streaming / Flink
          └── NON → Spark (batch) + stockage objet (S3/MinIO) + Parquet
                    + entrepôt cloud (BigQuery/Snowflake/Databricks) pour l'analytique
```

> 💡 **La vérité qui dérange** : Pour l'immense majorité des entreprises, les
> données « tiennent dans une seule machine » bien équipée. DuckDB et pandas
> couvrent énormément de besoins. Le « vrai » Big Data (péta-octets, cluster)
> concerne une minorité d'acteurs. Savoir **quand on n'en a pas besoin** est
> une compétence aussi précieuse que savoir le déployer.

---

## 5. Tendances et pour aller plus loin

- **Lakehouse** : convergence data lake + data warehouse (Delta Lake, Apache
  Iceberg, Hudi) : le standard émergent.
- **Modern Data Stack** : ingestion (Airbyte/Fivetran) + entrepôt
  (Snowflake/BigQuery) + transformation (dbt) + BI (Looker).
- **DataOps / MLOps** : industrialiser pipelines et modèles (CI/CD, monitoring,
  MLflow).
- **Data Mesh** : gouvernance décentralisée par domaine métier.
- **IA générative & Big Data** : les LLM s'entraînent sur des pétaoctets ; le
  **RAG** branche un LLM sur vos données d'entreprise.
- **Streaming-first** : de plus en plus d'architectures « temps réel par défaut ».

### Pour continuer à pratiquer

- Refaire les TPs sur **vos propres données** métier : c'est là que tout
  s'éclaire.
- Augmenter `--scale` dans le générateur pour « sentir » le volume.
- Faire les TPs **Docker** (Kafka, MinIO) pour toucher les vrais outils.
- Se créer un compte cloud gratuit (BigQuery sandbox, Databricks Community
  Edition) pour s'exercer sur des services managés.
- Participer à des compétitions **Kaggle** pour le ML.

---

## 6. Bibliographie

**Architecture & data engineering**
- Martin Kleppmann, *Designing Data-Intensive Applications*, O'Reilly (2017).
- Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly (2022).

**Big Data & écosystème**
- Tom White, *Hadoop: The Definitive Guide*, O'Reilly.
- Holden Karau et al., *Learning Spark* (2e éd.), O'Reilly.
- Neha Narkhede et al., *Kafka: The Definitive Guide*, O'Reilly.

**Machine learning**
- Aurélien Géron, *Hands-On Machine Learning*, O'Reilly.
- Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning* (PDF
  gratuit).

**Visualisation**
- Edward Tufte, *The Visual Display of Quantitative Information*.
- Claus O. Wilke, *Fundamentals of Data Visualization* (en ligne).
- Cole Nussbaumer Knaflic, *Storytelling with Data*.

**Culture & société**
- Mayer-Schönberger & Cukier, *Big Data: A Revolution…* (2013).
- CNIL, *Guides RGPD* (en ligne).

---

> **Merci d'avoir suivi cette formation !** Tout le matériel reste à votre
> disposition. Le meilleur moyen de consolider : **construire votre propre
> pipeline** sur un jeu de données qui vous tient à cœur.
