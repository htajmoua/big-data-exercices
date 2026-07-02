# Module 2 : Stocker la donnée massive

**Durée indicative : 3h30** · Jour 1, plage 3h30 → 7h00

> Prérequis : Module 1. Aucune installation lourde n'est nécessaire : on
> comprend les concepts, puis on les pratique avec des équivalents légers.

## Objectifs

À la fin de ce module, vous saurez :

1. Expliquer le **défi du stockage massif** : scale-up vs scale-out, stockage
   distribué et tolérance aux pannes.
2. Décrire le fonctionnement de **HDFS** (blocs, réplication, NameNode/DataNode)
   et manipuler des fichiers distribués avec `hdfs dfs`.
3. Choisir le bon **format de fichier** (CSV, JSON, Parquet, ORC, Avro) et
   comprendre pourquoi le colonnaire (Parquet) domine en analytique.
4. **Importer** des données externes (fichiers, bases relationnelles) vers un
   système Big Data.
5. Expliquer le principe du **NoSQL** (4 familles) et le théorème **CAP**.
6. Comparer les grandes **distributions** (Cloudera, Hortonworks, MapR) et le
   basculement du stockage HDFS vers le **stockage objet** cloud (S3, MinIO).

## Plan

1. [Le défi du stockage massif](#1-le-défi-du-stockage-massif)
2. [HDFS : le stockage distribué](#2-hdfs--le-stockage-distribué)
3. [Les formats de fichiers](#3-les-formats-de-fichiers)
4. [Importer et charger dans le stockage](#4-importer-et-charger-dans-le-stockage)
5. [NoSQL : au-delà des tables](#5-nosql--au-delà-des-tables)
6. [Distributions et bascule vers le cloud](#6-distributions-et-bascule-vers-le-cloud)
7. [Travaux pratiques](#7-travaux-pratiques)
8. [Références](#8-références)

---

## 1. Le défi du stockage massif

Reprenons l'analogie de la plage du Module 1. Le premier problème qui se pose
quand les données dépassent une machine, c'est **où les stocker**. Un disque dur
fait quelques téraoctets. Au-delà, il faut répartir sur plusieurs machines, et
gérer les pannes (un disque sur mille tombe **chaque jour** dans un grand
cluster).

Deux stratégies s'opposent :

- **Scale-up** (montée en puissance verticale) : acheter une machine toujours
  plus grosse (plus de disques, plus de RAM). Simple, mais on atteint vite un
  plafond, et le coût explose.
- **Scale-out** (montée en charge horizontale) : ajouter beaucoup de machines
  ordinaires et répartir les données dessus. C'est le pari du Big Data.

**Hadoop** (2006) est le premier framework open source à proposer un stockage
distribué sur du **matériel bon marché** (*commodity hardware*), tolérant aux
pannes. Son socle de stockage, **HDFS**, repose sur une idée simple : découper
les fichiers en morceaux, les répartir sur beaucoup de machines, et **répliquer**
chaque morceau pour que la perte d'une machine ne fasse jamais perdre de donnée.

> 💡 **Idée maîtresse** : Un cluster de stockage distribué doit supposer que
> **les machines tombent en panne**, non pas comme un accident rare mais comme
> un événement normal. La donnée survit parce qu'elle existe en plusieurs
> exemplaires, pas parce que le matériel serait fiable.

> ✅ **À retenir** : On **rapproche le calcul de la donnée** plutôt que
> l'inverse : déplacer des téraoctets vers un programme est lent, alors on
> envoie le petit programme là où vivent les données. Ce principe de *data
> locality* est détaillé au Module 3, côté traitement.

---

## 2. HDFS : le stockage distribué

**HDFS** (*Hadoop Distributed File System*) découpe chaque gros fichier en
**blocs** (128 Mo par défaut) et répartit ces blocs sur de nombreuses
machines. Chaque bloc est **répliqué** (3 copies par défaut) pour résister aux
pannes.

```
Fichier de 1 Go  →  8 blocs de 128 Mo
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
   ┌─────────┐   ┌─────────┐   ┌─────────┐
   │DataNode1│   │DataNode2│   │DataNode3│   ... (cluster)
   │ B1 B4 B7│   │ B1 B2 B5│   │ B2 B3 B6│   chaque bloc en 3 exemplaires
   └─────────┘   └─────────┘   └─────────┘
        ▲
   ┌──────────┐
   │ NameNode │  ← garde la « carte » : quel bloc sur quelle machine
   └──────────┘
```

- Le **NameNode** est le cerveau : il connaît l'emplacement de chaque bloc
  (les *métadonnées*). C'est un point critique (on le sécurise par un
  *standby*).
- Les **DataNodes** stockent les blocs et exécutent les calculs locaux.

### Écriture et tolérance aux pannes

Quand un client écrit un fichier, HDFS le découpe en blocs et écrit chaque bloc
sur un premier DataNode, qui le recopie « en cascade » vers un deuxième, puis un
troisième. Si un DataNode tombe, le NameNode s'en aperçoit (plus de *heartbeat*)
et **recrée** les blocs manquants ailleurs, pour retrouver le niveau de
réplication voulu. La donnée reste disponible en permanence.

> ✅ **À retenir** : HDFS privilégie le **débit** (lire de gros fichiers
> séquentiellement) sur la **latence** (accès aléatoire rapide). Il est conçu
> pour « *write once, read many* » : on écrit une fois, on lit souvent. Ce
> n'est **pas** une base de données transactionnelle.

### Manipuler HDFS en pratique

Sur un vrai cluster, on parle à HDFS en ligne de commande, avec une syntaxe
proche d'Unix :

```bash
hdfs dfs -ls /data                      # lister
hdfs dfs -mkdir /data/orders            # créer un dossier
hdfs dfs -put orders.csv /data/orders/  # envoyer un fichier local vers HDFS
hdfs dfs -cat /data/orders/orders.csv   # afficher
hdfs dfs -get /data/orders/orders.csv . # récupérer en local
```

Avec un **stockage objet** (S3/MinIO), la logique est identique, via des URI
`s3://bucket/chemin/fichier`. C'est ce que fait le TP optionnel Docker.

> 💡 **Aujourd'hui** : Le cloud a largement remplacé HDFS par du **stockage
> objet** (Amazon S3, Google Cloud Storage, Azure Blob, ou **MinIO** en local).
> Le principe reste le même : stockage distribué, durable, peu coûteux. Nos
> TPs « réels » utilisent **MinIO**, compatible S3.

---

## 3. Les formats de fichiers

Stocker en CSV, c'est simple mais inefficace à grande échelle. Le format compte
autant que le contenu, et les formats **colonnes** changent tout :

| Format | Type | Avantages | Inconvénients |
|--------|------|-----------|---------------|
| **CSV** | texte, lignes | universel, lisible | volumineux, pas de typage, lent |
| **JSON / JSONL** | texte, semi-structuré | souple, imbriqué | volumineux, lent à parser |
| **Parquet** | binaire, **colonnes** | compact, typé, ultra-rapide à requêter | pas lisible à l'œil |
| **ORC** | binaire, colonnes | proche de Parquet, optimisé Hive | écosystème plus restreint |
| **Avro** | binaire, lignes | idéal pour le streaming, schéma évolutif | moins bon en analytique |

> 💡 **Analogie : la bibliothèque** : Un CSV, c'est un **roman** : pour trouver
> toutes les dates citées, vous lisez tout. Un fichier **Parquet**, c'est une
> bibliothèque où chaque **colonne est rangée séparément** : vous voulez la
> colonne « montant » ? Vous ne lisez **que** ce rayon. Sur des milliards de
> lignes et 200 colonnes, ne lire que 3 colonnes change tout.

> ✅ **À retenir** : En analytique Big Data, **Parquet est le format par
> défaut**. On convertit presque toujours le CSV/JSON brut en Parquet à
> l'ingestion. Gain typique : **5 à 10× moins de volume**, requêtes bien plus
> rapides.

```python
import pandas as pd
df = pd.read_csv("data/orders.csv")
df.to_parquet("data/orders.parquet")     # conversion en une ligne
```

---

## 4. Importer et charger dans le stockage

Les données viennent de partout. Avant de pouvoir les stocker proprement, il
faut les faire entrer dans le système. Quelques modes d'ingestion :

| Source | Outil / méthode | Régime |
|--------|-----------------|--------|
| Fichiers (CSV, JSON, logs) | copie / `put`, watch de dossier | batch ou micro-batch |
| Base relationnelle (MySQL, PostgreSQL) | **Sqoop** (historique), connecteurs JDBC, dbt | batch |
| API REST | scripts, connecteurs (Airbyte) | batch ou flux |
| Flux d'événements | **Kafka**, **NiFi** | streaming |
| Capteurs IoT | MQTT → Kafka | streaming |

> 💡 **Sqoop** (*SQL-to-Hadoop*) était l'outil historique pour transférer
> en masse des bases relationnelles vers HDFS. Aujourd'hui largement remplacé
> par des connecteurs JDBC (Spark lit directement une base SQL) et des outils
> modernes comme **Airbyte** ou **Fivetran**.

Exemple : Spark lit directement une base relationnelle via JDBC.

```python
df = (spark.read.format("jdbc")
      .option("url", "jdbc:postgresql://localhost/shop")
      .option("dbtable", "orders")
      .option("user", "analyst")
      .load())
```

> ✅ **À retenir** : Le traitement de ces données (ETL, calcul distribué,
> streaming) fait l'objet du Module 3. Ici, on se concentre sur **faire entrer**
> la donnée et sous **quelle forme** on la range.

---

## 5. NoSQL : au-delà des tables

Les bases **relationnelles** (SQL) sont rigides : schéma fixe, et difficiles à
répartir sur des centaines de machines. Le **NoSQL** (*Not Only SQL*) regroupe
des bases pensées pour la **scalabilité horizontale** et des données souples.
Quatre familles :

| Famille | Modèle | Exemples | Bon pour |
|---------|--------|----------|----------|
| **Clé-valeur** | une clé → une valeur | Redis, DynamoDB | cache, sessions, ultra-rapide |
| **Document** | documents JSON | MongoDB, CouchDB | catalogues, données semi-structurées |
| **Colonnes** | familles de colonnes | Cassandra, HBase | écriture massive, séries temporelles |
| **Graphe** | nœuds + relations | Neo4j, JanusGraph | réseaux sociaux, recommandation |

### Le théorème CAP

Une base distribuée ne peut garantir simultanément que **2 des 3** propriétés :

- **C**onsistency (cohérence) : tout le monde voit la même donnée.
- **A**vailability (disponibilité) : le système répond toujours.
- **P**artition tolerance (tolérance au partitionnement réseau) :
  obligatoire dès qu'on a plusieurs machines.

Comme P est imposé en distribué, on choisit en pratique entre **CP** (cohérent
mais peut refuser de répondre) et **AP** (répond toujours, mais peut servir une
donnée un peu périmée).

> ⚠️ **Attention** : NoSQL ne veut **pas** dire « sans SQL » ni « meilleur que
> SQL ». Cela veut dire « **pas seulement** relationnel ». Pour des données
> bien structurées avec des transactions, une bonne vieille base SQL reste
> souvent le meilleur choix. On choisit l'outil selon le besoin.

---

## 6. Distributions et bascule vers le cloud

Installer et maintenir Hadoop « à la main » est complexe. Des éditeurs ont
proposé des **distributions** clés en main (comme les distributions Linux) :

| Distribution | Histoire |
|--------------|----------|
| **Cloudera** | Pionnier, distribution la plus répandue |
| **Hortonworks** | 100 % open source ; **fusionné avec Cloudera en 2019** |
| **MapR** | Performances et HDFS propriétaire ; **racheté par HPE en 2019** |

> 💡 **Le grand basculement** : Au milieu des années 2010, le **cloud** a
> changé la donne. Plutôt qu'installer un cluster Hadoop, on loue des services
> managés. Côté stockage, HDFS cède la place au **stockage objet** :
>
> | Brique Hadoop | Équivalent cloud managé |
> |---------------|-------------------------|
> | HDFS | Amazon S3, Google Cloud Storage, Azure Blob |
> | MapReduce/Spark | AWS EMR, Google Dataproc, **Databricks** |
> | Hive | Amazon Athena, BigQuery, Snowflake |
> | Kafka | Amazon MSK, Confluent Cloud |
>
> Résultat : on ne gère plus de serveurs, on paie à l'usage. **Databricks**
> (fondé par les créateurs de Spark) et **Snowflake** dominent aujourd'hui le
> marché de l'analytique cloud.

> ✅ **À retenir** : L'« écosystème Hadoop » historique cède la place à un
> écosystème **cloud + stockage objet**. Les *concepts* (stockage distribué,
> tolérance aux pannes, formats colonnaires) restent identiques, c'est pourquoi
> on les apprend.

---

## 7. Travaux pratiques

Le dossier [`tps/`](./tps/) contient :

- **TP 1 : Formats et Parquet** : convertir le jeu fil rouge du CSV au
  **Parquet**, comparer les tailles et la vitesse de lecture, vérifier le
  typage, et découvrir le **partitionnement** par dossiers. *(notebook,
  ~50 min)* → [`tps/tp1-formats-et-parquet/`](./tps/tp1-formats-et-parquet/)
- **TP 2 (optionnel, Docker) : Stockage objet avec MinIO** : démarrer MinIO,
  créer un *bucket*, y déposer un fichier de données et le relire depuis
  Python, le tout comme un mini data lake S3. *(notebook + Docker, ~30 min)*
  → [`tps/tp2-stockage-objet-minio/`](./tps/tp2-stockage-objet-minio/)

---

## 8. Références

- Tom White, *Hadoop: The Definitive Guide*, O'Reilly : la référence Hadoop.
- [Documentation Apache Parquet](https://parquet.apache.org/docs/).
- Eric Brewer, *CAP Theorem* (2000) : l'origine du compromis distribué.
- [Documentation MinIO](https://min.io/docs/minio/linux/index.html).
- Martin Kleppmann, *Designing Data-Intensive Applications*, O'Reilly (2017).
