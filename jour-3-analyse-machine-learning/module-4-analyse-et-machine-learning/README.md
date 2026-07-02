# Module 4 : Analyse & machine learning

**Durée indicative : 7 heures** · Jour 3 (journée complète)

> Prérequis : Modules 1 à 3. Notions de statistiques (moyenne, corrélation).
> Aucune connaissance préalable en machine learning n'est requise.

## Objectifs

À la fin de ce module, vous saurez :

1. Situer le **machine learning** comme composante de l'IA et de l'analyse de
   données.
2. Distinguer les **trois familles** : régression, classification, clustering.
3. **Préparer** les données et faire du **feature engineering**.
4. Entraîner et **évaluer** rigoureusement un modèle avec scikit-learn.
5. Comprendre l'**ensemble learning** (forêts aléatoires, gradient boosting).
6. Passer à l'échelle avec le **ML distribué** (Spark MLlib).

## Plan

1. [IA, machine learning, data science : qui est qui ?](#1-ia-machine-learning-data-science--qui-est-qui-)
2. [Apprentissage supervisé vs non supervisé](#2-apprentissage-supervisé-vs-non-supervisé)
3. [Préparer les données et le feature engineering](#3-préparer-les-données-et-le-feature-engineering)
4. [La régression : prédire un nombre](#4-la-régression--prédire-un-nombre)
5. [La classification : prédire une catégorie](#5-la-classification--prédire-une-catégorie)
6. [Le clustering : découvrir des groupes](#6-le-clustering--découvrir-des-groupes)
7. [Bien évaluer un modèle](#7-bien-évaluer-un-modèle)
8. [Ensemble learning](#8-ensemble-learning)
9. [Le ML distribué avec Spark MLlib](#9-le-ml-distribué-avec-spark-mllib)
10. [Outils du marché](#10-outils-du-marché)
11. [Travaux pratiques](#11-travaux-pratiques)
12. [Références](#12-références)

---

## 1. IA, machine learning, data science : qui est qui ?

Ces termes se chevauchent. Mettons de l'ordre :

```
┌─ INTELLIGENCE ARTIFICIELLE ────────────────────────────┐
│  faire faire à une machine des tâches « intelligentes »  │
│  ┌─ MACHINE LEARNING ──────────────────────────────┐    │
│  │  apprendre des règles À PARTIR DES DONNÉES        │    │
│  │  (au lieu de les programmer à la main)            │    │
│  │   ┌─ DEEP LEARNING ──────────────────┐            │    │
│  │   │  ML par réseaux de neurones        │            │    │
│  │   │  profonds (images, texte, voix)    │            │    │
│  │   └────────────────────────────────────┘            │    │
│  └────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────┘
```

- **IA** : le domaine large (depuis les années 1950).
- **Machine learning (ML)** : apprendre des motifs à partir d'exemples.
- **Deep learning** : du ML avec des réseaux de neurones profonds.
- **Data science** : la **démarche** (question → données → analyse → décision)
  qui mobilise ML, statistiques et visualisation.

> 💡 **L'idée clé du ML** : En programmation classique, on écrit les **règles**
> et la machine produit des réponses. En ML, on fournit des **exemples**
> (données + réponses) et la machine **découvre les règles** toute seule.
>
> ```
> Classique :  Règles + Données  → Réponses
> ML        :  Données + Réponses → Règles (le « modèle »)
> ```

---

## 2. Apprentissage supervisé vs non supervisé

| Type | On dispose de… | But | Exemples |
|------|----------------|-----|----------|
| **Supervisé** | données **étiquetées** (X → y connu) | prédire y pour de nouveaux X | régression, classification |
| **Non supervisé** | données **sans étiquette** (X seul) | découvrir une structure | clustering, réduction de dimension |
| **Renforcement** | un environnement + récompenses | apprendre une stratégie | robotique, jeux |

Les **trois familles** au programme de cette formation :

- **Régression** (supervisé) : prédire un **nombre** (le CA du mois prochain).
- **Classification** (supervisé) : prédire une **catégorie** (client va-t-il
  partir : oui/non).
- **Clustering** (non supervisé) : **regrouper** sans étiquette (segments de
  clients qui se ressemblent).

> 💡 **Analogie** : Apprentissage **supervisé** : un élève avec un corrigé
> (chaque exercice a sa bonne réponse). **Non supervisé** : un explorateur sans
> carte qui regroupe ce qui se ressemble. **Renforcement** : un enfant qui
> apprend à marcher par essais, erreurs et récompenses.

---

## 3. Préparer les données et le feature engineering

> *« Garbage in, garbage out »* : un modèle ne vaut que ses données. La
> préparation est l'étape la plus déterminante.

### 3.1 Étapes de préparation

1. **Nettoyer** : valeurs manquantes, doublons, aberrations (*outliers*).
2. **Encoder** les variables catégorielles :
   - *One-hot encoding* : `channel` → colonnes `web/mobile/store` (0/1).
   - *Ordinal* : pour des catégories ordonnées (`petit < moyen < grand`).
3. **Mettre à l'échelle** les variables numériques :
   - *Standardisation* : centrer-réduire (moyenne 0, écart-type 1).
   - *Normalisation* : ramener dans `[0, 1]`.
   Indispensable pour les modèles sensibles aux distances (k-NN, SVM, k-means).
4. **Découper** : *train* / *test* (et parfois *validation*) : voir §7.

### 3.2 Le feature engineering

Créer de **nouvelles variables** plus parlantes pour le modèle. C'est souvent
ce qui distingue un bon modèle d'un modèle médiocre.

Exemples sur le fil rouge e-commerce :

| Variable brute | *Feature* construite | Pourquoi |
|----------------|----------------------|----------|
| `order_ts` | jour de la semaine, mois, week-end (0/1) | capter la saisonnalité |
| commandes d'un client | nombre de commandes, panier moyen, récence | profil d'achat |
| `signup_date` | ancienneté en jours | fidélité |
| commandes | **RFM** : Récence, Fréquence, Montant | segmentation marketing classique |

> ✅ **À retenir** : *« Le feature engineering, c'est là où l'expertise métier
> entre dans le modèle. »* Un algorithme ne connaît pas votre métier ; vous, si.
> Transformer cette connaissance en variables est votre valeur ajoutée.

### 3.3 Les Pipelines scikit-learn

Pour éviter les fuites de données (*data leakage*) et garder un code propre, on
enchaîne préparation + modèle dans un **`Pipeline`** :

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

pipe = Pipeline([
    ("scale", StandardScaler()),
    ("model", RandomForestClassifier(random_state=0)),
])
pipe.fit(X_train, y_train)        # prépare PUIS entraîne, d'un bloc
```

> ⚠️ **Attention : la fuite de données** : Si vous standardisez sur **tout** le
> jeu (train + test) avant de découper, le modèle « voit » indirectement le
> test → score trop optimiste, illusoire. Le `Pipeline` calcule les paramètres
> de préparation **uniquement sur le train**. Toujours préparer après le découpage.

---

## 4. La régression : prédire un nombre

**But** : prédire une valeur continue `y` à partir de variables `X`.

### Régression linéaire

Le modèle le plus simple : une droite (ou un hyperplan).
`y = a₁x₁ + a₂x₂ + … + b`. On cherche les coefficients qui minimisent l'erreur
(somme des carrés des écarts).

```python
from sklearn.linear_model import LinearRegression
model = LinearRegression().fit(X_train, y_train)
y_pred = model.predict(X_test)
```

### Métriques de régression

| Métrique | Sens | Idéal |
|----------|------|-------|
| **MAE** | erreur absolue moyenne (en €) | proche de 0 |
| **RMSE** | racine de l'erreur quadratique moyenne (pénalise les gros écarts) | proche de 0 |
| **R²** | part de variance expliquée (0 à 1) | proche de 1 |

> 💡 **Lecture du R²** : `R² = 0` : le modèle ne fait pas mieux que prédire la
> moyenne. `R² = 1` : prédictions parfaites. `R² < 0` : pire que la moyenne (le
> modèle est mauvais).

---

## 5. La classification : prédire une catégorie

**But** : prédire une **classe** (oui/non, A/B/C). Notre cas fil rouge : prédire
si un client est **VIP** d'après son comportement d'achat.

### Quelques algorithmes

| Algorithme | Idée | Forces |
|------------|------|--------|
| **Régression logistique** | une frontière linéaire + probabilité | simple, interprétable |
| **k plus proches voisins (k-NN)** | « dis-moi qui sont tes voisins… » | intuitif, sans entraînement |
| **Arbre de décision** | suite de questions oui/non | très interprétable |
| **SVM** | meilleure frontière séparatrice (marge max) | efficace en haute dimension |
| **Forêt aléatoire / boosting** | combiner beaucoup d'arbres | souvent les meilleurs (§8) |

```python
from sklearn.linear_model import LogisticRegression
clf = LogisticRegression(max_iter=1000).fit(X_train, y_train)
proba = clf.predict_proba(X_test)[:, 1]   # probabilité d'être VIP
```

### Métriques de classification

Sur un problème **déséquilibré** (peu de VIP), l'*accuracy* (taux de bonnes
réponses) **trompe** : prédire « jamais VIP » donne 90 % d'accuracy si 10 % de
VIP ! On regarde donc :

| Métrique | Question à laquelle elle répond |
|----------|----------------------------------|
| **Précision** | parmi les « VIP prédits », combien le sont vraiment ? |
| **Rappel (*recall*)** | parmi les vrais VIP, combien ai-je retrouvés ? |
| **F1-score** | moyenne harmonique précision/rappel |
| **Matrice de confusion** | vrais/faux positifs et négatifs, en détail |
| **AUC-ROC** | capacité à classer, tous seuils confondus (0,5 = hasard, 1 = parfait) |

> ⚠️ **Attention : le piège de l'accuracy** : Sur données déséquilibrées,
> raisonnez **précision/rappel** et matrice de confusion, jamais l'accuracy
> seule. Un détecteur de fraude qui dit « jamais de fraude » a 99,9 %
> d'accuracy… et ne sert à rien.

---

## 6. Le clustering : découvrir des groupes

**But** (non supervisé) : regrouper les individus qui se ressemblent, **sans
étiquette**. Cas fil rouge : **segmenter** la clientèle pour adapter le
marketing.

### k-means

L'algorithme le plus connu : on choisit `k` groupes, l'algorithme place `k`
centres et assigne chaque point au centre le plus proche, itérativement.

```python
from sklearn.cluster import KMeans
km = KMeans(n_clusters=4, random_state=0, n_init=10).fit(X_scaled)
labels = km.labels_         # le segment de chaque client
```

> 💡 **Choisir k : la méthode du coude** : On trace l'inertie (compacité des
> groupes) en fonction de `k`. Le « coude » de la courbe suggère un bon `k` :
> au-delà, ajouter des groupes n'apporte plus grand-chose.

Autres méthodes : **DBSCAN** (groupes de forme libre, détecte le bruit),
**clustering hiérarchique** (dendrogramme).

> ⚠️ **Attention** : k-means est sensible à l'**échelle** des variables : un
> client avec un montant en milliers d'euros et un âge en dizaines doit être
> **standardisé** avant, sinon le montant écrase tout.

### Réduction de dimension (PCA)

L'**ACP** (Analyse en Composantes Principales / PCA) compresse de nombreuses
variables en quelques **axes** qui capturent l'essentiel de la variance. Utile
pour **visualiser** des données à 10 dimensions sur un plan 2D, et pour
accélérer les modèles.

---

## 7. Bien évaluer un modèle

### 7.1 Train / test : ne jamais tricher

On entraîne sur une partie des données (*train*), on évalue sur une partie
**jamais vue** (*test*). Sinon, on mesure la capacité à **réciter**, pas à
**généraliser**.

```python
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0, stratify=y)
```

### 7.2 Sur-apprentissage vs sous-apprentissage

```
Sous-apprentissage      Bon équilibre         Sur-apprentissage
(underfitting)                                 (overfitting)
modèle trop simple    apprend les vrais       apprend le bruit ;
mauvais partout       motifs ; généralise     parfait sur train,
                                               mauvais sur test
```

> 💡 **Analogie** : Un élève qui **comprend** le cours réussit des exercices
> inédits (bon équilibre). Un élève qui **récite par cœur** échoue dès qu'on
> change l'énoncé (sur-apprentissage). Un élève qui n'a rien révisé échoue
> partout (sous-apprentissage).

### 7.3 La validation croisée

Pour une estimation plus robuste, on découpe en `k` plis (*folds*) : on
entraîne sur `k-1`, on teste sur le dernier, et on tourne. La moyenne des `k`
scores est plus fiable qu'un seul découpage.

```python
from sklearn.model_selection import cross_val_score
scores = cross_val_score(pipe, X, y, cv=5, scoring="f1")
print(scores.mean(), "±", scores.std())
```

---

## 8. Ensemble learning

L'**apprentissage d'ensemble** combine plusieurs modèles « faibles » en un
modèle « fort ». Deux grandes stratégies :

| Stratégie | Principe | Exemple phare |
|-----------|----------|---------------|
| **Bagging** | entraîner beaucoup de modèles en parallèle sur des sous-échantillons, puis **voter/moyenner** | **Random Forest** |
| **Boosting** | entraîner des modèles **en séquence**, chacun corrigeant les erreurs du précédent | **Gradient Boosting**, XGBoost, LightGBM |

> 💡 **Analogie : la sagesse des foules** : Demandez à une seule personne le
> poids d'un bœuf : elle se trompe. Demandez à mille personnes et faites la
> **moyenne** : étonnamment juste. Le *bagging* (forêt aléatoire), c'est ça :
> la moyenne de centaines d'arbres, chacun imparfait, donne un excellent
> prédicteur. Le *boosting*, c'est une équipe où chacun se concentre sur les
> erreurs que les autres ont laissées.

```python
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
rf = RandomForestClassifier(n_estimators=200, random_state=0)
gb = GradientBoostingClassifier(random_state=0)
```

> ✅ **À retenir** : Sur des données **tabulaires** (lignes/colonnes, comme
> notre e-commerce), les méthodes d'ensemble à base d'arbres (Random Forest,
> **XGBoost/LightGBM**) sont souvent **les plus performantes** : bien avant le
> deep learning, réservé aux images, texte et son.

---

## 9. Le ML distribué avec Spark MLlib

Quand les données ne tiennent plus sur une machine, scikit-learn ne suffit
plus. **Spark MLlib** porte le ML à l'échelle du cluster, avec une API très
proche.

```python
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml import Pipeline

assembler = VectorAssembler(inputCols=features, outputCol="features_raw")
scaler = StandardScaler(inputCol="features_raw", outputCol="features")
rf = RandomForestClassifier(featuresCol="features", labelCol="is_vip")

pipeline = Pipeline(stages=[assembler, scaler, rf])
model = pipeline.fit(train_df)        # entraînement distribué
```

> 💡 **Quand passer à MLlib ?** : Tant que vos données tiennent en RAM (jusqu'à
> quelques Go), **scikit-learn est plus simple et souvent plus rapide**. On
> passe à Spark MLlib quand le jeu d'entraînement dépasse une machine. Comme
> souvent : *commencez simple, distribuez seulement si nécessaire*.

---

## 10. Outils du marché

| Catégorie | Outils |
|-----------|--------|
| **Bibliothèques Python** | **scikit-learn** (le socle), **XGBoost/LightGBM** (boosting), PyTorch/TensorFlow (deep learning) |
| **ML distribué** | **Spark MLlib**, Dask-ML |
| **Plateformes (AutoML / MLOps)** | **Dataiku**, **Amazon SageMaker**, Azure ML, Google Vertex AI, DataRobot, H2O.ai |
| **Notebooks** | **Jupyter**, Google Colab, Databricks |
| **Suivi d'expériences** | MLflow, Weights & Biases |

> 💡 **L'AutoML** (Dataiku, SageMaker Autopilot, H2O…) automatise le choix du
> modèle et le réglage des hyperparamètres. Pratique pour démarrer vite, mais
> comprendre ce qui se passe « sous le capot » (ce module !) reste essentiel
> pour interpréter, déboguer et avoir confiance dans les résultats.

---

## 11. Travaux pratiques

Le dossier [`tps/`](./tps/) contient :

- **TP 1 : Régression : prédire le chiffre d'affaires** : préparer les
  features temporelles, entraîner une régression linéaire puis une forêt,
  comparer MAE/RMSE/R². *(notebook, ~60 min)*
- **TP 2 : Classification : détecter les clients VIP** : feature engineering
  RFM, pipeline scikit-learn, gérer le déséquilibre, lire la matrice de
  confusion et l'AUC. *(notebook, ~75 min)*
- **TP 3 : Clustering : segmenter la clientèle** : construire les features RFM,
  standardiser, choisir `k` (méthode du coude), interpréter les segments,
  visualiser en 2D via PCA. *(notebook, ~60 min)*
- **TP 4 (optionnel) : Le même modèle en Spark MLlib** : refaire la
  classification VIP avec MLlib pour voir l'API distribuée. *(notebook, ~40 min)*

---

## 12. Références

- Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras &
  TensorFlow*, O'Reilly : référence pédagogique incontournable.
- [Documentation scikit-learn](https://scikit-learn.org/stable/) : exemples et
  *user guide* d'excellente qualité.
- Trevor Hastie et al., *The Elements of Statistical Learning* (gratuit en PDF)
  : le fond théorique.
- [Spark MLlib Guide](https://spark.apache.org/docs/latest/ml-guide.html).
