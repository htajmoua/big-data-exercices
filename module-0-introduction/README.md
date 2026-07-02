# Module 0 : Introduction & accueil

**Durée indicative : 30 minutes** · Avant le démarrage du jour 1

Ce module préliminaire pose le cadre de la formation : organisation des
journées, prérequis, et vérification de votre environnement technique. Il est
destiné à être parcouru **avant** le début de la formation pour que vous
arriviez prêt(e) le jour J.

## Plan

1. [Le formateur](#1-le-formateur)
2. [Sommaire des cinq jours](#2-sommaire-des-cinq-jours)
3. [Horaires & déroulement d'une journée type](#3-horaires--déroulement-dune-journée-type)
4. [Prérequis techniques (compétences)](#4-prérequis-techniques-compétences)
5. [Prérequis matériels](#5-prérequis-matériels)
6. [Recommandations techniques](#6-recommandations-techniques)
7. [Le fil rouge : un mini e-commerce](#7-le-fil-rouge--un-mini-e-commerce)
8. [Méthode pédagogique](#8-méthode-pédagogique)
9. [Que faire avant le jour 1 ?](#9-que-faire-avant-le-jour-1-)

---

## 1. Le formateur

**Hamza Tajmouati** : *Head of AI* chez **Iktos** (Paris).

Iktos est une société française d'intelligence artificielle dédiée à la chimie
et à la découverte de médicaments. Mon rôle me conduit à concevoir et à mettre
en production des systèmes de traitement de données et d'apprentissage
automatique à grande échelle : ingestion de gros volumes, pipelines de
données, entraînement de modèles et restitution des résultats.

Cette formation s'adresse à des profils data (analystes, statisticiens,
développeur·euse·s, chefs de projet, consultants BI) qui veulent **comprendre
l'écosystème Big Data** et savoir **transformer une donnée brute en décision**.
L'angle est résolument pratique : on alterne court exposé théorique et travaux
pratiques guidés, le tout exécutable sur un simple ordinateur portable.

---

## 2. Sommaire des cinq jours

### Jour 1 : Fondamentaux & stockage (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00 – 0h30 | Accueil, setup, ce module 0 | Vérification d'environnement |
| 0h30 – 3h30 | **Module 1** : Fondamentaux du Big Data | Définitions, les « V », marché, ROI, RGPD, architecture type |
| 3h30 – 7h00 | **Module 2** : Stocker la donnée massive | HDFS, formats (Parquet), import, NoSQL & CAP, distributions & cloud |

### Jour 2 : Traiter & faire circuler la donnée (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00 – 7h00 | **Module 3** : Traiter & faire circuler la donnée | MapReduce & Spark, SQL (Hive/DuckDB), Pig, ETL, streaming (Kafka) |

### Jour 3 : Analyse & machine learning (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00 – 7h00 | **Module 4** : Analyse & ML | Préparation, feature engineering, régression, classification, clustering, ensemble learning, ML distribué |

### Jour 4 : Visualisation des données (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00 – 7h00 | **Module 5** : Visualisation | Principes dataviz, choix des graphiques, Matplotlib/Seaborn/Plotly, tableaux de bord (Streamlit) |

### Jour 5 : Projet fil rouge & conclusion (7 h)

| Plage | Module | Contenu |
|-------|--------|---------|
| 0h00 – 6h00 | **Projet fil rouge** | Pipeline complet : ingestion → stockage → traitement → ML → tableau de bord |
| 6h00 – 7h00 | **Module 6** : Conclusion | Bonnes pratiques, pièges, bibliographie, pour aller plus loin |

**Total : 35 heures** réparties sur 5 journées, dont environ 50 % en travaux
pratiques.

---

## 3. Horaires & déroulement d'une journée type

Chaque journée commence à **9h00** et se termine à **17h30**.

| Plage | Activité |
|-------|----------|
| 09h00 – 10h30 | Bloc 1 (cours + TP) |
| 10h30 – 10h45 | **Pause matin** (15 min) |
| 10h45 – 12h30 | Bloc 2 (cours + TP) |
| 12h30 – 13h30 | **Pause déjeuner** (1 h) |
| 13h30 – 15h15 | Bloc 3 (cours + TP) |
| 15h15 – 15h30 | **Pause après-midi** (15 min) |
| 15h30 – 17h30 | Bloc 4 (cours + TP, débrief journée) |

Soit **7 heures effectives** par jour. Les pauses sont l'occasion d'échanger
librement et de poser des questions hors session.

---

## 4. Prérequis techniques (compétences)

La formation suppose que vous êtes à l'aise avec :

- **SQL de base** : lire une table, écrire un `SELECT ... WHERE ...`, une
  jointure simple, un `GROUP BY`.
- **Notions de statistiques** : moyenne, médiane, écart-type, corrélation.
- **Un langage de programmation** : les exemples sont en **Python**. Savoir
  lire une boucle, une fonction, une liste suffit pour démarrer ; les
  notebooks sont progressifs et abondamment commentés.
- **Ligne de commande** : naviguer dans des dossiers, installer un paquet avec
  `pip` ou `conda`, lancer un script.

En revanche, **aucune connaissance préalable** n'est requise en :

- Hadoop, Spark, Kafka ou tout autre outil Big Data,
- Machine learning,
- Architecture distribuée.

Si vous n'êtes pas certain de votre niveau Python, regardez les premières
cellules du
[TP 1 du module 1](../jour-1-fondamentaux-stockage/module-1-fondamentaux-big-data/tps/)
: vous devriez comprendre la majorité du code sans difficulté.

---

## 5. Prérequis matériels

Vous devez disposer **avant la formation** d'un poste de travail respectant les
caractéristiques suivantes :

| Élément | Minimum | Recommandé |
|---------|---------|------------|
| Système d'exploitation | macOS, Linux ou Windows 10/11 | macOS ou Linux |
| Processeur | 4 cœurs | 8 cœurs |
| Mémoire vive (RAM) | **8 Go** | 16 Go |
| Espace disque libre | **15 Go** | 25 Go |
| Java (JDK) | **17+** (requis par Spark) | 17 |
| Docker | facultatif (TPs avancés) | installé |
| Connexion internet | 5 Mbps stable | 20+ Mbps |
| Navigateur | Chrome / Firefox récent | Chrome |

**Point d'attention** : **Spark a besoin de Java 17+**. Le script
`check_env.py` vérifie sa présence. Si Java manque, installez un JDK depuis
[Adoptium](https://adoptium.net). Les TPs « réels » (Kafka, MinIO) requièrent
**Docker**, mais ils restent optionnels.

---

## 6. Recommandations techniques

Pour ne pas perdre de temps sur l'installation pendant la formation :

### Avant la formation (idéalement 24 h avant le jour 1)

1. **Installer Miniconda** (ou Anaconda) :
   <https://docs.conda.io/en/latest/miniconda.html>
   Alternative : Python 3.11+ avec `venv`.
2. **Installer un JDK 17+** : <https://adoptium.net> (nécessaire à Spark).
3. **Cloner ou télécharger** le dépôt de formation.
4. **Créer l'environnement** :

   ```bash
   conda env create -f environment.yml
   conda activate big-data-course
   ```

5. **Vérifier l'installation** :

   ```bash
   python check_env.py
   ```

   Vous devez voir une ligne `[OK]` pour chaque paquet requis **et** pour Java.

6. **Générer les données du fil rouge** :

   ```bash
   python data/generate_data.py
   ```

7. **Tester l'ouverture d'un notebook** :

   ```bash
   jupyter lab
   ```

### Outils complémentaires (optionnels mais utiles)

- **VS Code** ou **DBeaver** (client SQL graphique) en complément de Jupyter.
- **Docker Desktop** si vous voulez faire les TPs « réels » (Kafka, MinIO).
- **`git`** pour suivre vos modifications.

### En cas de difficulté d'installation

Si `check_env.py` signale un paquet manquant ou si Spark/Java pose problème,
**prévenir le formateur en amont** : on prévoira 15 min en début de jour 1
pour dépanner.

---

## 7. Le fil rouge : un mini e-commerce

Pour rendre la formation concrète, **un seul jeu de données nous accompagne
du premier au dernier jour** : un mini e-commerce fictif (clients, produits,
commandes, événements web). Chaque module ajoute une brique sur ces mêmes
données :

```
Données brutes  →  Stockage  →  ETL & SQL  →  Streaming  →  ML  →  Dashboard
  (Module 1)       (Module 2)    (Module 3)    (Module 3)  (Mod 4)  (Mod 5)
```

À la fin (jour 5), vous assemblez toutes ces briques en un **pipeline
décisionnel complet**. Voir [`data/README.md`](../data/README.md).

---

## 8. Méthode pédagogique

- **Cours magistral court** (≈ 30 % du temps) suivi de mise en pratique.
- **Travaux pratiques** sur notebooks Jupyter : énoncé à compléter + solution
  commentée fournie en fin de session.
- **Alternance théorie / pratique** : chaque concept est introduit puis
  immédiatement appliqué.
- **Projet fil rouge** de fin de formation pour consolider les acquis.
- **Évaluation continue** par les exercices et un quiz récapitulatif en fin de
  chaque journée.

Tout le matériel (cours, slides, TPs, solutions) reste disponible **après la
formation**.

---

## 9. Que faire avant le jour 1 ?

Liste de contrôle minimale :

- [ ] J'ai installé Miniconda ou Python 3.11+
- [ ] J'ai installé un JDK 17+ (pour Spark)
- [ ] J'ai créé l'environnement avec `environment.yml`
- [ ] `python check_env.py` affiche **OK** partout (paquets + Java)
- [ ] J'ai généré les données avec `python data/generate_data.py`
- [ ] J'ai testé l'ouverture de Jupyter Lab
- [ ] (Optionnel) J'ai installé Docker pour les TPs avancés
- [ ] J'ai bloqué les cinq journées dans mon agenda, pauses comprises

Bonne formation !
