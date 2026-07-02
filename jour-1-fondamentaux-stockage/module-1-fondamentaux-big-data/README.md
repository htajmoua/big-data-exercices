# Module 1 : Fondamentaux du Big Data

**Durée indicative : 3 heures** · Jour 1, plage 0h30 → 3h30

> Prérequis : aucune connaissance préalable. De la curiosité et une vague
> idée de ce qu'est une base de données suffisent.

## Objectifs

À la fin de ce module, vous saurez :

1. Expliquer ce qu'on appelle « Big Data » et pourquoi le terme est apparu.
2. Caractériser un problème Big Data avec les **« V »** (Volume, Vélocité,
   Variété, Véracité, Valeur).
3. Situer le marché, les ordres de grandeur et les principaux cas d'usage.
4. Évaluer **quand** une approche Big Data est justifiée : et quand elle ne
   l'est pas.
5. Décrire les enjeux **métier** (ROI, organisation) et **réglementaires**
   (RGPD, éthique).
6. Lire une **architecture Big Data type** et nommer ses grandes briques.

## Plan

1. [D'où vient le « Big Data » ?](#1-doù-vient-le--big-data-)
2. [Les « V » du Big Data](#2-les--v--du-big-data)
3. [Big Data ou pas ? Savoir trancher](#3-big-data-ou-pas--savoir-trancher)
4. [Le marché et les cas d'usage](#4-le-marché-et-les-cas-dusage)
5. [Enjeux métier : ROI et organisation](#5-enjeux-métier--roi-et-organisation)
6. [Enjeux réglementaires : RGPD et éthique](#6-enjeux-réglementaires--rgpd-et-éthique)
7. [Anatomie d'une architecture Big Data](#7-anatomie-dune-architecture-big-data)
8. [Travaux pratiques](#8-travaux-pratiques)
9. [Références](#9-références)

---

## 1. D'où vient le « Big Data » ?

Le terme **Big Data** désigne l'ensemble des **données trop volumineuses,
trop rapides ou trop variées** pour être traitées par les outils
traditionnels (un tableur, une base de données relationnelle sur un seul
serveur). Ce n'est pas une technologie, c'est une **situation** : celle où la
donnée déborde des outils classiques.

> 💡 **Analogie** : Imaginez que vous deviez compter les grains de sable d'une
> plage. Avec un seau (un tableur), vous y arriverez pour une poignée de
> sable. Pour toute la plage, il faut une autre approche : répartir le travail
> entre **mille personnes** qui comptent chacune un petit carré, puis
> additionner. Le Big Data, c'est exactement ça : **diviser pour régner** sur
> des machines en parallèle.

### Pourquoi maintenant ?

Trois forces se sont combinées au tournant des années 2000-2010 :

- **Explosion des sources de données** : web, smartphones, réseaux sociaux,
  capteurs (IoT), logs applicatifs. Chaque clic, chaque trajet, chaque achat
  laisse une trace.
- **Effondrement du coût du stockage** : le gigaoctet, qui coûtait des
  milliers d'euros dans les années 1980, coûte aujourd'hui quelques centimes.
  Stocker « au cas où » est devenu rationnel.
- **Démocratisation du calcul distribué** : des outils open source (Hadoop en
  2006, Spark en 2010) ont rendu accessible à tous ce que seuls Google ou
  Yahoo savaient faire.

### Un repère chronologique

| Année | Jalon |
|-------|-------|
| 1997 | Première mention documentée de « big data » (NASA, visualisation) |
| 2003-2004 | Google publie **GFS** et **MapReduce** (papiers fondateurs) |
| 2006 | **Hadoop** devient un projet Apache (Doug Cutting, Yahoo) |
| 2009 | Lancement du terme « Data Scientist » comme métier |
| 2010 | Naissance de **Spark** (UC Berkeley) |
| 2014 | Spark devient le moteur de référence, plus rapide que MapReduce |
| 2015+ | Cloud (AWS, GCP, Azure) : le Big Data devient un **service** |
| 2020+ | Convergence Big Data / IA : les LLM s'entraînent sur des pétaoctets |

> ✅ **À retenir** : Le Big Data n'est pas né d'une invention unique mais de la
> rencontre entre **trop de données** et des **outils enfin capables** de les
> traiter à coût raisonnable.

---

## 2. Les « V » du Big Data

On caractérise traditionnellement le Big Data par des mots commençant par
« V ». Au départ trois, puis cinq. Ce sont des **grilles de lecture**, pas une
définition rigide.

### 2.1 Volume

La quantité de données. Les ordres de grandeur :

| Unité | Taille | Exemple parlant |
|-------|--------|-----------------|
| Ko (kilo) | 10³ octets | une page de texte |
| Mo (méga) | 10⁶ | une chanson MP3 |
| Go (giga) | 10⁹ | un film HD |
| **To (téra)** | 10¹² | 250 000 chansons |
| **Po (péta)** | 10¹⁵ | toutes les lettres jamais postées aux USA en un an |
| Eo (exa) | 10¹⁸ | le trafic internet mondial mensuel (ordre de grandeur) |

On commence en général à parler de Big Data **à partir du téraoctet**, et
surtout quand les données **ne tiennent plus sur une seule machine**.

### 2.2 Vélocité

La **vitesse** à laquelle les données arrivent et doivent être traitées. Un
relevé de capteur toutes les millisecondes, des millions de transactions
bancaires par seconde, un flux Twitter en temps réel… On distingue :

- le traitement **par lots** (*batch*) : on accumule puis on traite (ex. :
  rapport quotidien) ;
- le traitement **en flux** (*streaming*) : on traite au fil de l'eau, en
  quasi temps réel (ex. : détection de fraude pendant la transaction).

### 2.3 Variété

La **diversité des formats**. On distingue :

- **Structuré** : tables avec colonnes typées (SQL, CSV). ~20 % des données.
- **Semi-structuré** : JSON, XML, logs : une structure, mais souple.
- **Non structuré** : texte libre, images, son, vidéo. ~80 % des données du
  monde, et la part qui croît le plus vite.

> 💡 **Analogie** : Une base relationnelle classique, c'est une **armoire à
> tiroirs étiquetés** : tout doit rentrer dans une case prévue. Le Big Data,
> c'est un **entrepôt** où l'on peut jeter en vrac documents, photos et
> bobines de film, puis décider plus tard comment les ranger. C'est la logique
> du *data lake* (lac de données) : *stocker d'abord, structurer ensuite*.

### 2.4 Véracité

La **fiabilité** des données. Plus on collecte, plus on récolte aussi du
bruit : doublons, valeurs manquantes, fautes de saisie, capteurs défaillants.
« *Garbage in, garbage out* » : une analyse n'est jamais meilleure que la
donnée qui l'alimente. Une grande partie du métier consiste à **nettoyer**.

### 2.5 Valeur

Le « V » le plus important : et le plus oublié. Collecter des pétaoctets ne
sert à rien si on n'en tire **aucune décision**. La valeur est l'objectif
final : *passer de la donnée brute à la décision stratégique*. C'est le fil
conducteur de toute la formation.

> ✅ **À retenir** : Volume, Vélocité, Variété décrivent le **problème
> technique**. Véracité et Valeur décrivent l'**enjeu métier**. Un projet qui
> ignore les deux derniers V produit une usine à gaz coûteuse et inutile.

---

## 3. Big Data ou pas ? Savoir trancher

Le piège du débutant : croire que tout problème de données est un problème Big
Data. **La plupart ne le sont pas.** Posez-vous ces questions :

| Question | Si « oui » → indice Big Data |
|----------|------------------------------|
| Mes données tiennent-elles dans la RAM d'un bon PC (~32 Go) ? | **Non** |
| Une base PostgreSQL/MySQL bien indexée suffit-elle ? | **Non** |
| Dois-je traiter un flux continu à haute fréquence ? | **Oui** |
| Ai-je des formats très hétérogènes (texte + images + logs) ? | **Oui** |
| Le volume croît-il plus vite que ma capacité d'une seule machine ? | **Oui** |

> ⚠️ **Attention : le piège du « Big Data washing »** : Beaucoup de projets
> étiquetés « Big Data » manipulent quelques gigaoctets qu'un simple `pandas`
> ou une base SQL traiteraient en quelques secondes. Déployer un cluster
> Hadoop pour 2 Go de données, c'est **louer un camion pour transporter une
> baguette**. La règle d'or : *commencez simple, distribuez seulement quand
> une seule machine ne suffit plus.*

Dans cette formation, nos jeux de données sont **volontairement petits** pour
tourner sur votre laptop, mais nous utilisons les **mêmes outils et les mêmes
méthodes** que sur des pétaoctets. C'est l'apprentissage des méthodes qui
compte, pas la taille.

---

## 4. Le marché et les cas d'usage

### 4.1 Quelques ordres de grandeur

- Le marché mondial du Big Data & analytics est estimé à **plus de 300 Md$**
  par an au milieu des années 2020, avec une croissance à deux chiffres.
- La France compte plusieurs dizaines de milliers de postes liés à la data
  (data engineers, data scientists, data analysts), parmi les profils les plus
  recherchés.
- ~**2,5 trillions** d'octets de données seraient créés chaque jour dans le
  monde (ordre de grandeur, sources variables).

> *Sources : IDC, Statista, MarketsandMarkets (rapports 2023-2025). Chiffres
> approximatifs, à prendre comme ordres de grandeur.*

### 4.2 Cas d'usage par secteur

| Secteur | Exemple d'usage Big Data |
|---------|--------------------------|
| 🛒 **Retail / e-commerce** | Recommandation produit, prévision de la demande, segmentation client |
| 🏦 **Banque / assurance** | Détection de fraude en temps réel, scoring de risque |
| 🏭 **Industrie** | Maintenance prédictive (capteurs IoT), optimisation de production |
| 🩺 **Santé** | Analyse d'imagerie médicale, suivi épidémiologique, génomique |
| 🚆 **Transport** | Optimisation d'itinéraires, prédiction de trafic, covoiturage |
| 📱 **Tech / réseaux sociaux** | Fil d'actualité personnalisé, ciblage publicitaire, modération |
| ⚡ **Énergie** | Prévision de consommation, équilibrage du réseau (*smart grid*) |

Notre fil rouge : un **e-commerce** : couvre plusieurs de ces usages :
segmentation client, prévision de chiffre d'affaires, détection de
comportements, tableau de bord décisionnel.

---

## 5. Enjeux métier : ROI et organisation

### 5.1 Le ROI d'un projet data

Un projet Big Data coûte cher (infrastructure, profils rares, temps). Le
**retour sur investissement** (ROI) doit être pensé dès le départ :

```
ROI = (gains générés − coûts du projet) / coûts du projet
```

Les **gains** prennent plusieurs formes :

- **Revenus supplémentaires** : meilleure recommandation → plus de ventes.
- **Coûts évités** : maintenance prédictive → moins de pannes.
- **Risques réduits** : détection de fraude → moins de pertes.
- **Décisions plus rapides** : tableau de bord temps réel → réactivité.

> ⚠️ **Attention** : Le piège classique est de mesurer le succès en téraoctets
> stockés ou en technologies déployées, au lieu de **valeur métier produite**.
> Un bon projet data commence par **la question métier**, pas par l'outil.

### 5.2 Les profils d'une équipe data

| Rôle | Mission principale |
|------|--------------------|
| **Data Engineer** | Construit les pipelines : ingestion, stockage, transformation |
| **Data Analyst** | Explore, agrège, restitue (dashboards, rapports) |
| **Data Scientist** | Modélise : ML, statistiques, prédiction |
| **ML Engineer** | Met les modèles en production et les surveille |
| **Data Steward / DPO** | Gouvernance, qualité, conformité (RGPD) |
| **Chief Data Officer** | Stratégie data à l'échelle de l'organisation |

Cette formation vous fait **toucher à tous ces rôles** : vous serez tour à
tour ingénieur (jours 2), scientifique (jour 3) et analyste (jour 4).

---

## 6. Enjeux réglementaires : RGPD et éthique

Collecter beaucoup de données implique des **responsabilités**.

### 6.1 Le RGPD en 6 idées clés

Le **Règlement Général sur la Protection des Données** (RGPD / GDPR), en
vigueur dans l'UE depuis 2018, encadre le traitement des **données
personnelles** (toute information se rapportant à une personne identifiable).

1. **Finalité** : on collecte pour un but précis et déclaré, pas « au cas où ».
2. **Minimisation** : seulement les données nécessaires à ce but.
3. **Consentement** : la personne doit accepter, clairement.
4. **Droit d'accès et d'effacement** : « droit à l'oubli ».
5. **Sécurité** : protéger les données (chiffrement, accès restreint).
6. **Responsabilité** (*accountability*) : être capable de **prouver** sa
   conformité.

Sanctions possibles : jusqu'à **4 % du chiffre d'affaires mondial** ou 20 M€.

### 6.2 Techniques de protection

- **Anonymisation** : rendre impossible de réidentifier une personne
  (irréversible).
- **Pseudonymisation** : remplacer les identifiants par des pseudonymes
  (réversible avec une clé). C'est ce que fait notre générateur de données :
  des **noms fictifs** (Faker), aucune personne réelle.
- **Chiffrement** au repos et en transit.
- **Contrôle d'accès** : qui peut voir quoi.

> ✅ **À retenir** : Le RGPD n'est pas qu'une contrainte juridique : c'est un
> **gage de confiance**. Les jeux de données de cette formation sont 100 %
> synthétiques, précisément pour illustrer cette bonne pratique.

### 6.3 Éthique et biais

Au-delà du droit : un modèle entraîné sur des données biaisées **reproduit et
amplifie** ces biais (discrimination à l'embauche, scoring de crédit injuste…).
La vigilance éthique fait partie du métier de data scientist.

---

## 7. Anatomie d'une architecture Big Data

Toutes les architectures Big Data, des plus simples aux plus complexes,
s'organisent autour de **cinq couches**. Retenez ce schéma : il structure tout
le reste de la formation.

```
┌─────────────────────────────────────────────────────────────┐
│  5. RESTITUTION    Dashboards, rapports, API   →  DÉCISION    │  ← Module 5
├─────────────────────────────────────────────────────────────┤
│  4. ANALYSE        ML, statistiques, requêtes analytiques     │  ← Module 4
├─────────────────────────────────────────────────────────────┤
│  3. TRAITEMENT     MapReduce, Spark, ETL (batch & streaming)  │  ← Module 3
├─────────────────────────────────────────────────────────────┤
│  2. STOCKAGE       HDFS, NoSQL, data lake (S3/MinIO)          │  ← Module 2-3
├─────────────────────────────────────────────────────────────┤
│  1. INGESTION      Kafka, NiFi, connecteurs, API, fichiers    │  ← Module 3
└─────────────────────────────────────────────────────────────┘
        ▲
   SOURCES : web, capteurs IoT, bases métier, logs, fichiers
```

- **Ingestion** : faire entrer la donnée dans le système, par lots ou en flux.
- **Stockage** : la conserver de façon distribuée, durable et peu coûteuse.
- **Traitement** : la nettoyer, l'agréger, la transformer (ETL).
- **Analyse** : en extraire des modèles, des prédictions, des indicateurs.
- **Restitution** : la rendre lisible et actionnable pour décider.

> 💡 **Analogie : l'usine** : Pensez à une usine agroalimentaire : la matière
> première **arrive** (ingestion), elle est **stockée** en silos (stockage),
> **transformée** sur la chaîne (traitement), **contrôlée** par le labo qualité
> (analyse), puis **emballée et expédiée** vers le client (restitution). Le Big
> Data, c'est la même chaîne, mais pour la donnée.

Chaque jour de la formation explore une ou deux de ces couches. Le **jour 5**
les assemble en un pipeline complet sur le fil rouge e-commerce.

---

## 8. Travaux pratiques

Le dossier [`tps/`](./tps/) contient :

- **TP 1 : Cartographie d'un cas Big Data** : à partir d'un cas métier décrit,
  identifier les « V » en jeu, classer la nature des données et esquisser
  l'architecture sur les 5 couches. *(papier/markdown, ~30 min)*
- **TP 2 : Premiers pas sur les données du fil rouge** : charger les fichiers
  e-commerce avec `pandas`, mesurer leur volume, leur variété et leur
  véracité (valeurs manquantes), produire un premier diagnostic. *(notebook,
  ~45 min)*

---

## 9. Références

- Doug Cutting & Mike Cafarella, *Hadoop* (2006) : le projet fondateur.
- Jeffrey Dean & Sanjay Ghemawat, *MapReduce: Simplified Data Processing on
  Large Clusters*, Google (2004).
- Viktor Mayer-Schönberger & Kenneth Cukier, *Big Data: A Revolution That Will
  Transform How We Live, Work, and Think* (2013) : vulgarisation de référence.
- CNIL : [Guide RGPD pour les développeurs](https://www.cnil.fr/fr/la-cnil-publie-un-guide-rgpd-pour-les-developpeurs).
- Martin Kleppmann, *Designing Data-Intensive Applications*, O'Reilly (2017) :
  la bible des architectures de données (pour aller plus loin).
