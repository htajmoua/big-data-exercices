# Module 3 : Traiter & faire circuler la donnée

**Durée indicative : 7 heures** · Jour 2 (journée complète)

> Prérequis : Modules 1 et 2 (le stockage est acquis). Bases de SQL bienvenues
> (on les revoit).

## Objectifs

À la fin de ce module, vous saurez :

1. Comprendre le **calcul distribué** : le principe de *data locality*, le modèle
   **MapReduce** et le rôle de **YARN** comme arbitre des ressources.
2. Maîtriser **Spark**, le moteur unifié : DataFrames, évaluation paresseuse,
   DAG et shuffle, cache et partitions.
3. Interroger de gros volumes en **SQL** avec **Hive** (concept) et **DuckDB**
   (pratique).
4. Situer **Pig** et son langage de flux de données.
5. Construire un **pipeline ETL** (Extract, Transform, Load) propre et
   reproductible.
6. Mettre en place un **flux de données en streaming** avec Kafka et
   Spark Structured Streaming.
7. Connaître la **boîte à outils du data scientist** (notebooks, plateformes,
   ETL, BI, langages, orchestration).

## Plan

1. [De la donnée brute au système : vue d'ensemble](#1-de-la-donnée-brute-au-système--vue-densemble)
2. [Le calcul distribué : data locality, MapReduce, YARN](#2-le-calcul-distribué--data-locality-mapreduce-yarn)
3. [Spark, le moteur unifié](#3-spark-le-moteur-unifié)
4. [Hive : du SQL sur des fichiers](#4-hive--du-sql-sur-des-fichiers)
5. [DuckDB : notre Hive de poche](#5-duckdb--notre-hive-de-poche)
6. [Pig : le flux de données pas à pas](#6-pig--le-flux-de-données-pas-à-pas)
7. [L'ETL : Extract, Transform, Load](#7-letl--extract-transform-load)
8. [Le streaming : Kafka, NiFi, Spark, Storm](#8-le-streaming--kafka-nifi-spark-storm)
9. [La boîte à outils du data scientist](#9-la-boîte-à-outils-du-data-scientist)
10. [Travaux pratiques](#10-travaux-pratiques)
11. [Références](#11-références)

---

## 1. De la donnée brute au système : vue d'ensemble

La couche **gestion des données** est le travail du *data engineer*. Son but :
transformer un chaos de fichiers et de flux en **données propres, organisées,
interrogeables**. On suit toujours le même cheminement :

```
SOURCES          INGESTION        STOCKAGE          TRAITEMENT      EXPLOITATION
CSV, JSON,   →   import / Kafka →  HDFS / S3 / →    ETL / SQL  →    analyse,
bases, API       NiFi              data lake        (Spark)         ML, dashboards
```

Le **stockage** (les trois premières colonnes) a été traité au Module 2 : HDFS,
formats de fichiers, ingestion. Ce module se concentre sur le **traitement**
(le calcul) et sur la mise en **mouvement** de la donnée (le flux).

Deux grands régimes coexistent, qu'on retrouve tout au long du module :

- **Batch** (par lots) : on traite un gros paquet de données à intervalle
  régulier (la nuit, toutes les heures). Simple, robuste.
- **Streaming** (en flux) : on traite chaque événement à son arrivée. Réactif,
  mais plus complexe.

> ✅ **À retenir** : *Batch* répond à « que s'est-il passé hier ? », *streaming*
> à « que se passe-t-il maintenant ? ». La plupart des entreprises font les
> deux (architecture dite **lambda** ou **kappa**).

---

## 2. Le calcul distribué : data locality, MapReduce, YARN

Une fois la donnée stockée sur des dizaines de machines, comment la
**calculer** ? Impossible de tout rapatrier sur un seul ordinateur : les
volumes le dépassent, et le réseau serait saturé. La solution tient en trois
briques historiques : *data locality* (l'idée), **MapReduce** (le modèle) et
**YARN** (l'arbitre).

### 2.1 Data locality : déplacer le calcul, pas la donnée

L'idée maîtresse du calcul distribué est contre-intuitive. Plutôt que d'apporter
la donnée au programme, on **envoie le programme là où vit la donnée**. Déplacer
des téraoctets vers un programme est lent, alors qu'un programme ne pèse que
quelques kilo-octets : on déplace le petit, pas le gros.

> 💡 **Analogie : l'aiguille dans la botte de foin** : au lieu d'apporter la
> botte de foin (1 To) à l'aiguille (le programme), on **envoie l'aiguille**
> (quelques Ko de code) là où vit le foin. Chaque machine calcule sur sa
> portion locale, en parallèle, sans transfert massif.

**Hadoop** (2006) est le premier framework open source à résoudre à la fois le
stockage *et* le calcul distribués, sur du matériel bon marché (*commodity
hardware*). On a vu le stockage (HDFS) au Module 2 ; voyons maintenant le
calcul.

### 2.2 MapReduce : le modèle historique

**MapReduce** est le modèle de calcul distribué inspiré de la programmation
fonctionnelle. Il repose sur deux fonctions écrites par le développeur et un
regroupement automatique au milieu :

1. **Map** : chaque machine transforme sa portion de données en paires
   `(clé, valeur)`.
2. **Shuffle** : le système regroupe automatiquement toutes les valeurs d'une
   même clé (c'est la seule étape où les données traversent le réseau).
3. **Reduce** : on agrège les valeurs de chaque clé en un résultat.

L'exemple canonique est le **comptage de mots**. Suivons-le sur nos données du
fil rouge : compter les événements web **par type**.

| Étape | Ce qui se passe | Exemple |
|-------|-----------------|---------|
| **Map** | chaque machine lit sa portion et émet `(type, 1)` | `("page_view", 1)`, `("purchase", 1)`, `("page_view", 1)` |
| **Shuffle** | le système regroupe par clé (déplacement réseau) | `page_view → [1, 1]`, `purchase → [1]` |
| **Reduce** | on additionne chaque liste | `page_view → 2`, `purchase → 1` |

> 💡 **Analogie : le dépouillement électoral** : **Map**, chaque bureau de vote
> compte ses bulletins par candidat. **Shuffle**, on rassemble par candidat.
> **Reduce**, on additionne les totaux nationaux. Personne ne déplace tous les
> bulletins : chaque bureau travaille en parallèle.

> 💡 **Le shuffle, c'est le nerf de la guerre** : c'est la seule étape où les
> données traversent le réseau entre machines, souvent le maillon le plus
> coûteux. On retrouvera exactement cette idée dans Spark.

MapReduce a néanmoins deux limites qui l'ont rendu **historique** :

- **Tout passe par le disque** : MapReduce écrit le résultat de *chaque étape*
  sur HDFS. C'est lent.
- **Catastrophique en itératif** : un algorithme de machine learning répète des
  passes sur les mêmes données ; on relit et réécrit le disque à chaque tour.

> ⚠️ **Attention** : on ne code quasiment plus de MapReduce « à la main ». On
> l'apprend pour la culture, et parce que ses concepts (map, shuffle, reduce)
> **survivent dans Spark**, qui les exécute en mémoire.

### 2.3 YARN : le chef d'orchestre des ressources

**YARN** (*Yet Another Resource Negotiator*) gère les ressources du cluster :
combien de CPU et de RAM, sur quelle machine, à quel moment. C'est lui qui
permet à plusieurs jobs (MapReduce, Spark, etc.) de **cohabiter** sans se
marcher dessus.

| Composant | Rôle |
|-----------|------|
| **ResourceManager** | le chef unique, arbitre le CPU et la RAM de tout le cluster |
| **NodeManager** | un agent par machine, gère ses ressources locales |
| **ApplicationMaster** | pilote **un seul job** du début à la fin |
| **Container** | une tranche CPU + RAM réservée où tourne une tâche |

> 💡 **Analogie : l'open space partagé** : YARN, c'est le planning d'un open
> space. Il distribue les bureaux (CPU/RAM) entre les équipes (les jobs),
> arbitre les conflits, et s'assure que personne ne monopolise la salle.

> ✅ **À retenir** : HDFS stocke, MapReduce (ou Spark) calcule, **YARN
> arbitre**. Sans YARN, un seul type de job pourrait tourner à la fois.

---

## 3. Spark, le moteur unifié

**Apache Spark** (2010, Berkeley) est la révolution du calcul en mémoire. Son
idée clé : garder les données **en RAM** entre les étapes, au lieu de tout
réécrire sur disque comme MapReduce. Résultat : des gains de **10 à 100×** sur
les charges itératives, et une API unique pour le batch, le SQL, le streaming
et le machine learning.

### 3.1 Les concepts essentiels

| Concept | Définition |
|---------|------------|
| **RDD** | *Resilient Distributed Dataset* : collection distribuée, tolérante aux pannes (l'abstraction de base, bas niveau) |
| **DataFrame** | table distribuée à colonnes nommées (l'API moderne, comme un `pandas` distribué) |
| **Transformation** | opération **paresseuse** qui décrit un calcul (`filter`, `map`, `groupBy`) : rien ne s'exécute encore |
| **Action** | déclenche réellement le calcul (`count`, `collect`, `show`, `save`) |
| **Lazy evaluation** | Spark accumule les transformations et n'exécute qu'à la première action, en optimisant le tout |

Les API ont évolué. En pratique, en PySpark, **on écrit des DataFrames** :

- **RDD** (2011, bas niveau) : collection distribuée générique. Puissant mais
  verbeux, et sans optimisation automatique.
- **DataFrame** (2015, le standard) : table à colonnes nommées, **optimisée par
  Catalyst**. Concise : l'API à utiliser au quotidien.
- **Dataset** (typé, Scala/Java) : DataFrame plus typage fort à la compilation.
  Surtout utile en Scala ; en Python, on reste sur DataFrame.

> ✅ **À retenir** : en PySpark, on ne descend au RDD que pour des cas très
> particuliers. Le DataFrame est plus court *et* plus rapide, grâce à
> l'optimiseur.

### 3.2 L'évaluation paresseuse (lazy)

Spark ne calcule rien tant qu'on ne le lui demande pas explicitement. Les
**transformations** décrivent le calcul ; seule une **action** le déclenche.

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("demo").getOrCreate()
orders = spark.read.csv("data/orders.csv", header=True, inferSchema=True)

# transformations (paresseuses) : Spark note la recette, rien ne s'exécute
result = orders.groupBy("channel").count()

# action : déclenche tout le plan, optimisé
result.show()
```

> 💡 **Analogie : la recette vs le plat** : les transformations sont la recette
> (« hacher l'oignon, puis le faire revenir »). Tant que vous ne dites pas
> « **sers le plat** » (l'action), rien ne cuit. Spark lit toute la recette
> avant de commencer, ce qui lui permet d'optimiser (ne pas hacher ce qui ne
> sera pas servi).

### 3.3 Comment ça tourne : driver, executors, partitions

Un job Spark s'exécute selon une architecture maître/ouvriers :

- **Driver** : construit le plan et distribue le travail. Votre code y vit.
- **Executors** : les ouvriers, sur les machines du cluster, exécutent les
  tâches **en parallèle**.
- **Partition** : un morceau du jeu de données. **1 partition = 1 tâche.** Plus
  de partitions, plus de parallélisme.

> 👷 **Analogie** : le driver est le **chef de chantier** (il a le plan) ; les
> executors sont les **ouvriers** qui posent les briques chacun de leur côté.

En mode local (`local[*]`), on utilise la **même API** que sur un cluster de
1000 machines, mais sur son laptop. C'est ce qu'on fait dans les TPs.

### 3.4 DAG, stages et shuffle

Spark assemble les transformations en un **DAG** (graphe de dépendances), qu'il
découpe en *stages* séparés par les **shuffles**. On distingue deux familles de
transformations :

| Type | Comportement | Exemples | Coût |
|------|--------------|----------|------|
| **Narrow** | chaque partition se traite **sur place**, sans déplacer les données | `map`, `filter` | rapide |
| **Wide** | les données doivent **traverser le réseau** (c'est le shuffle) | `groupBy`, `join` | coûteux |

> ⚠️ **Attention** : le shuffle est l'opération la plus coûteuse. Moins de
> shuffles, plus rapide : c'est le premier réflexe d'optimisation Spark. On
> retrouve exactement l'idée du shuffle de MapReduce.

### 3.5 Cache & persist : garder en mémoire

Comme Spark est paresseux, sans cache il **recalcule tout depuis la source** à
chaque action. Le cache résout précisément ce problème.

```python
df = spark.read.parquet("orders.parquet")
df.cache()          # garde le résultat en RAM

# 1re action : calcule ET met en cache
df.filter(df.amount > 100).count()

# actions suivantes : relisent la RAM, pas le disque → bien plus rapide
df.groupBy("channel").count().show()
```

> ✅ **Quand l'utiliser** : dès qu'un même DataFrame est **réutilisé plusieurs
> fois** (exploration, ML itératif). C'est précisément ce que MapReduce ne
> savait pas faire, d'où le gain de 10 à 100×.

### 3.6 Les partitions : contrôler le parallélisme

Le nombre de partitions détermine le parallélisme. Il faut le régler :

- **Trop peu** de partitions : des cœurs restent inactifs, on n'exploite pas le
  cluster.
- **Trop** de partitions : surcoût de coordination, micro-tâches inefficaces.

```python
# 1 partition = 1 tâche = 1 cœur occupé
df.rdd.getNumPartitions()   # ex. 8

# regrouper avant d'écrire un seul fichier
(df.coalesce(1)
   .write.parquet("out/"))
```

Deux leviers : `repartition(n)` rééquilibre (avec shuffle) ; `coalesce(n)`
réduit sans shuffle, idéal juste avant d'écrire.

> ✅ **Règle simple** : visez environ 2 à 4 partitions par cœur disponible.
> C'est le premier réglage de performance Spark.

### 3.7 Catalyst : l'optimiseur intégré

Vous décrivez le *quoi* ; **Catalyst** décide le *comment* le plus efficace,
comme un moteur SQL. La méthode `.explain()` révèle le plan choisi.

```python
(orders
   .filter(orders.amount > 100)
   .select("channel", "amount")
   .explain())
# Catalyst pousse le filtre au plus tôt (predicate pushdown)
# et ne lit que les colonnes utiles (column pruning)
```

Deux optimisations phares : le **predicate pushdown** (filtrer avant de charger)
et le **column pruning** (ne lire que les colonnes demandées).

> ✅ **Conséquence** : deux codes différents menant au même résultat sont
> souvent exécutés **à l'identique**, car Catalyst les optimise de la même façon.

### 3.8 L'écosystème Spark

Spark n'est pas qu'un moteur, c'est une plateforme. Un seul moteur, plusieurs
visages, partageant la **même API** :

| Brique | Rôle |
|--------|------|
| **Spark SQL** | requêtes SQL sur des DataFrames |
| **Structured Streaming** | le même code, mais sur des flux (section 8) |
| **MLlib** | machine learning distribué (Module 4) |
| **GraphX** | calcul sur graphes |

> ✅ **À retenir** : batch, SQL, streaming et ML partagent la même API. C'est ce
> qui a fait gagner Spark.

### 3.9 Quand Spark, quand pandas ?

|  | pandas / DuckDB | Spark |
|--|-----------------|-------|
| **Taille des données** | tient en RAM (jusqu'à quelques Go) | dépasse une machine (To, Po) |
| **Exécution** | 1 machine, 1 process | cluster distribué |
| **Démarrage** | instantané | quelques secondes (session) |
| **Prise en main** | très simple | plus de concepts (partitions, shuffle, etc.) |

> ✅ **La règle d'or** : **commencer simple**. pandas ou DuckDB tant que les
> données tiennent en RAM ; on passe à Spark **seulement** quand une machine ne
> suffit plus. Déployer Spark sur 2 Go, c'est de la sur-ingénierie.

---

## 4. Hive : du SQL sur des fichiers

**Apache Hive** a démocratisé le Big Data en apportant **le SQL au-dessus de
Hadoop**. L'idée : écrire des requêtes `SELECT` familières, que Hive traduit en
jobs MapReduce/Spark exécutés sur le cluster. Un analyste n'a plus besoin de
savoir programmer en Java.

### Concepts clés de Hive

- **Schema-on-read** : contrairement à une base SQL classique (*schema-on-
  write*, où la structure est imposée à l'écriture), Hive applique le schéma
  **au moment de la lecture**. On dépose d'abord les fichiers, on déclare la
  table « par-dessus » ensuite.
- **Tables externes** : la table Hive n'est qu'une **vue logique** sur des
  fichiers HDFS. Supprimer la table ne supprime pas les fichiers.
- **Partitionnement** : on range les fichiers par dossiers (`/year=2024/
  month=03/`) pour que Hive ne lise que les partitions utiles (*partition
  pruning*).

```sql
-- Déclarer une table Hive « par-dessus » des fichiers existants
CREATE EXTERNAL TABLE orders (
  order_id INT, customer_id INT, amount DOUBLE, channel STRING
)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
LOCATION '/data/orders/';

-- Puis l'interroger comme une base classique
SELECT channel, COUNT(*) AS n, SUM(amount) AS ca
FROM orders
GROUP BY channel;
```

> ✅ **À retenir** : Hive = **SQL + fichiers distribués**. C'est le pont entre
> le monde des analystes (SQL) et celui des données massives. Ses héritiers
> cloud : **Amazon Athena**, **Google BigQuery**, **Spark SQL**.

> ⚠️ **Attention** : Hive est conçu pour l'**analytique** (requêtes lourdes sur
> de gros volumes), **pas** pour des mises à jour ligne par ligne ni des
> transactions rapides. Ce n'est pas un remplaçant de PostgreSQL pour une
> appli web.

---

## 5. DuckDB : notre Hive de poche

Installer Hive demande un cluster. Pour **apprendre les mêmes méthodes en
local**, on utilise **DuckDB** : une base analytique **en colonnes**, sans
serveur (comme SQLite mais pour l'analytique), qui requête directement des
fichiers CSV/Parquet en SQL. C'est l'outil idéal pour pratiquer le « SQL sur
fichiers » sur un laptop.

```python
import duckdb

# Requêter un CSV directement, sans rien importer
duckdb.sql("""
    SELECT channel, COUNT(*) AS n, ROUND(SUM(amount), 2) AS ca
    FROM 'data/orders.csv'
    WHERE amount IS NOT NULL
    GROUP BY channel
    ORDER BY ca DESC
""").show()
```

DuckDB lit aussi le Parquet, fait des jointures, des fenêtres analytiques
(`WINDOW`), et traite des fichiers plus gros que la RAM. **Les requêtes que
vous écrivez sont valables, à la syntaxe près, sur Hive, Athena ou BigQuery.**

> 💡 **Pourquoi DuckDB plutôt que pandas ?** Pour de l'agrégation SQL sur des
> fichiers, DuckDB est souvent **plus rapide** et plus économe en mémoire que
> pandas, tout en parlant le langage universel : **SQL**. Les deux sont
> complémentaires.

---

## 6. Pig : le flux de données pas à pas

**Apache Pig** propose un langage, le **Pig Latin**, à mi-chemin entre SQL et
la programmation : on décrit un **enchaînement d'étapes** de transformation.
Là où SQL dit *quoi* (déclaratif), Pig dit *comment*, étape par étape
(procédural).

```pig
-- Pig Latin : compter les commandes par canal
orders   = LOAD 'data/orders.csv' USING PigStorage(',')
           AS (order_id:int, customer_id:int, product_id:int,
               quantity:int, amount:double, channel:chararray, ts:chararray);
grouped  = GROUP orders BY channel;
result   = FOREACH grouped GENERATE group AS channel, COUNT(orders) AS n;
DUMP result;
```

> 💡 **Analogie** : SQL, c'est commander « **un café crème** » au serveur
> (vous dites le résultat voulu). Pig, c'est dire « moudre, tasser, extraire,
> faire mousser le lait, verser » (vous dites les étapes). Pig était apprécié
> pour les pipelines de transformation complexes difficiles à exprimer en SQL.

> ⚠️ **Pig est aujourd'hui largement obsolète** : Spark (DataFrames + SQL) fait
> tout ce que Pig faisait, en mieux. On le présente pour la **culture** et
> parce qu'on en croise encore dans des systèmes anciens. En pratique, on
> écrira l'équivalent en Spark dans les TPs.

---

## 7. L'ETL : Extract, Transform, Load

L'**ETL** est le cœur du métier de data engineer : récupérer la donnée, la
nettoyer/transformer, et la charger là où elle sera exploitée.

```
  EXTRACT          TRANSFORM                       LOAD
 ─────────        ───────────────────────         ──────────
 lire CSV,    →   nettoyer (valeurs manquantes,  → écrire en Parquet,
 JSON, base       doublons), typer, joindre,        charger dans une base
                  enrichir, agréger                 analytique / un entrepôt
```

### ETL vs ELT

- **ETL** (transformer **avant** de charger) : approche historique, adaptée
  quand la cible est rigide.
- **ELT** (charger d'abord, transformer **dans** la cible) : approche moderne
  du cloud. On charge le brut dans un entrepôt puissant (BigQuery, Snowflake)
  et on transforme avec du SQL (ex. **dbt**). Plus souple, car on garde le brut.

### Les étapes de transformation typiques

1. **Nettoyage** : valeurs manquantes, doublons, formats incohérents.
2. **Typage** : convertir les chaînes en nombres, dates, booléens.
3. **Jointures** : enrichir les commandes avec les infos client et produit.
4. **Agrégation** : calculer des indicateurs (CA par client, par mois).
5. **Validation** : vérifier des règles métier (montant ≥ 0, dates valides).

> ⚠️ **Attention : le nettoyage, c'est 80 % du travail** : une statistique
> célèbre veut que les data scientists passent la majorité de leur temps à
> **préparer** la donnée, pas à modéliser. Notre jeu fil rouge contient
> volontairement ~2 % de montants manquants : un bon ETL doit les détecter et
> décider quoi en faire (supprimer ? recalculer `quantity × unit_price` ?).

### Outils ETL du marché

- **Talend** : plateforme ETL graphique (glisser-déposer des composants).
- **Apache NiFi** : orchestration de flux de données par interface visuelle,
  excellent pour le temps réel et l'IoT.
- **dbt** : transformation en SQL, versionnée et testée (star de l'ELT moderne).
- **Apache Airflow** : orchestrateur qui planifie et enchaîne les étapes.

Dans le TP, nous construisons un ETL **en Python/pandas + Spark** : la logique
est identique à celle d'un Talend, mais en code (donc versionnable et testable).

---

## 8. Le streaming : Kafka, NiFi, Spark, Storm

Quand il faut réagir **en temps réel** (fraude, supervision, recommandation
instantanée), on passe au **traitement de flux**.

### 8.1 Kafka : le bus d'événements

Rappel du Module 2 : **Kafka** est un journal d'événements distribué. Vocabulaire :

| Terme | Définition |
|-------|------------|
| **Topic** | un canal nommé (ex. `web_events`) |
| **Partition** | un topic est découpé en partitions pour le parallélisme |
| **Producer** | publie des messages dans un topic |
| **Consumer** | lit les messages d'un topic |
| **Consumer group** | ensemble de consommateurs qui se répartissent la charge |
| **Offset** | position de lecture dans une partition (Kafka retient où on en est) |

```python
# Producteur Kafka (confluent-kafka) : publier un événement
from confluent_kafka import Producer
import json

producer = Producer({"bootstrap.servers": "localhost:9092"})
event = {"customer_id": 42, "event_type": "purchase", "amount": 79.9}
producer.produce("web_events", value=json.dumps(event))
producer.flush()
```

> 💡 **Pourquoi Kafka et pas une simple base ?** Kafka **découple** les
> systèmes. Le producteur n'a pas besoin de savoir qui consomme, ni que le
> consommateur soit en ligne. On peut brancher un nouveau consommateur (un
> dashboard, un modèle ML) **sans toucher** au producteur. C'est le système
> nerveux d'une architecture data moderne.

Kafka n'est pas qu'une simple file d'attente : c'est un **journal durable et
rejouable**. Les messages sont **répliqués** sur plusieurs *brokers* (un
*leader* sert les lectures/écritures, des *followers* copient), et **retenus**
un temps configuré (ex. 7 jours) même après lecture. On peut donc rejouer
l'historique ou brancher un nouveau consommateur qui repart de l'offset 0.

### 8.2 Spark Structured Streaming

Le même DataFrame Spark, mais alimenté en continu. On écrit une requête
« batch », Spark l'exécute en **micro-lots** sur le flux entrant.

```python
# Lire un flux Kafka et compter les événements par type, en continu
events = (spark.readStream.format("kafka")
          .option("kafka.bootstrap.servers", "localhost:9092")
          .option("subscribe", "web_events").load())

counts = events.groupBy("event_type").count()    # même code que le batch !

query = (counts.writeStream.outputMode("complete")
         .format("console").start())
query.awaitTermination()
```

> ✅ **À retenir** : la force de Spark, c'est **le même code** pour le batch et
> le streaming. On apprend une API, on l'applique aux deux mondes. Seules les
> sources `readStream`/`writeStream` changent ; l'agrégation est identique.

### 8.3 Le paysage complet

| Outil | Rôle | Quand l'utiliser |
|-------|------|------------------|
| **Kafka** | transport des événements (bus) | toujours, comme colonne vertébrale |
| **NiFi** | ingestion/routage visuel des flux | IoT, intégration de sources hétérogènes |
| **Spark Streaming** | traitement par micro-lots | calculs riches, réutiliser le code batch |
| **Storm / Flink** | traitement événement par événement | latence très faible (< 100 ms) |

> ✅ **À retenir** : Kafka **transporte**, Spark/Storm **traitent**, NiFi
> **route**. Dans la majorité des cas, Kafka + Spark suffisent.

---

## 9. La boîte à outils du data scientist

Au-delà des moteurs vus dans ce module, le quotidien data mobilise un large
outillage. Voici les grandes familles :

| Famille | Outils | À quoi ça sert |
|---------|--------|----------------|
| **Notebooks** | Jupyter, Google Colab, Databricks | explorer, coder, documenter (on les utilise en TP) |
| **Plateformes DS** | Dataiku, KNIME, SageMaker, Azure ML | pipelines ML visuels, low-code |
| **ETL / intégration** | Talend, NiFi, dbt, Airbyte | déplacer et transformer la donnée |
| **BI / dataviz** | Tableau, Power BI, Qlik, Looker | tableaux de bord pour décideurs |
| **Langages** | Python, R, Scala, SQL | le code de l'analyse |
| **Orchestration** | Airflow, Dagster, Prefect | planifier et enchaîner les pipelines |

> 💡 **Repère : code-first vs low-code** : les outils **code-first** (Python +
> Jupyter : flexibles, puissants) s'opposent aux outils **low-code** (Dataiku,
> Tableau : rapides, accessibles aux métiers). Cette formation est
> **code-first** : c'est le socle pour comprendre ce que les outils visuels font
> « sous le capot ».

---

## 10. Travaux pratiques

Le dossier [`tps/`](./tps/) contient six TP progressifs :

- **TP 1 : Premier job Spark** : découvrir la SparkSession, les DataFrames,
  transformations vs actions, l'évaluation paresseuse et `.explain()`, sur le
  jeu fil rouge en mode local.
  → [`tps/tp1-premier-job-spark/`](./tps/tp1-premier-job-spark/)
- **TP 2 : MapReduce à la main, puis Spark** : implémenter un word-count façon
  map/shuffle/reduce en Python pur, puis le réécrire en une ligne de Spark pour
  mesurer l'écart de concision et de vitesse.
  → [`tps/tp2-mapreduce-puis-spark/`](./tps/tp2-mapreduce-puis-spark/)
- **TP 3 : Requêtes SQL avec DuckDB (sur Parquet)** : requêter directement des
  fichiers Parquet en SQL, répondre à des questions métier (CA par canal, top
  clients, ventes par mois), comparer avec pandas.
  → [`tps/tp3-parquet-et-sql-duckdb/`](./tps/tp3-parquet-et-sql-duckdb/)
- **TP 4 : Pipeline ETL** : extraire les fichiers bruts, nettoyer les montants
  manquants, typer, joindre commandes + clients + produits, agréger, charger en
  Parquet. En pandas **et** en Spark.
  → [`tps/tp4-pipeline-etl/`](./tps/tp4-pipeline-etl/)
- **TP 5 : Streaming simulé avec Spark** : simuler un flux d'événements web
  (fichiers déposés par micro-lots) et calculer des indicateurs en continu avec
  Structured Streaming.
  → [`tps/tp5-streaming-simule-spark/`](./tps/tp5-streaming-simule-spark/)
- **TP 6 : Streaming réel avec Kafka** (optionnel, Docker) : produire les
  `web_events` dans un topic Kafka (Redpanda), les consommer avec Spark,
  visualiser dans la console Redpanda.
  → [`tps/tp6-streaming-kafka/`](./tps/tp6-streaming-kafka/)

---

## 11. Références

- Holden Karau et al., *Learning Spark*, O'Reilly : la référence Spark.
- [Documentation Apache Spark](https://spark.apache.org/docs/latest/).
- Jeffrey Dean & Sanjay Ghemawat, *MapReduce: Simplified Data Processing on
  Large Clusters* (Google, 2004) : l'article fondateur.
- Edward Capriolo et al., *Programming Hive*, O'Reilly.
- Mark Needham & DuckDB Labs, [documentation DuckDB](https://duckdb.org/docs/).
- Neha Narkhede et al., *Kafka: The Definitive Guide*, O'Reilly.
- [Spark Structured Streaming Programming Guide](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html).
- Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly (2022).
</content>
</invoke>
