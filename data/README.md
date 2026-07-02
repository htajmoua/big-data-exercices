# Données de la formation

Ce dossier contient le jeu de données **« fil rouge »** utilisé tout au long
de la formation : un mini e-commerce fictif. Travailler sur un seul univers
métier d'un module à l'autre permet de voir comment chaque brique technique
(stockage, ETL, SQL, streaming, ML, dataviz) s'enchaîne sur les **mêmes
données**.

## Générer les données

Les fichiers ne sont pas versionnés (voir `.gitignore`). Générez-les une fois :

```bash
python data/generate_data.py            # tailles par défaut
python data/generate_data.py --scale 5  # 5× plus de lignes (pour « sentir » le volume)
```

Tout est **synthétique et reproductible** (graine fixée). Les identités sont
fictives, produites par la bibliothèque [Faker](https://faker.readthedocs.io/).

## Fichiers produits

| Fichier | Description | Colonnes principales |
|---------|-------------|----------------------|
| `customers.csv` | Clients | `customer_id, name, city, age, signup_date, segment` |
| `products.csv` | Catalogue | `product_id, product_name, category, unit_price` |
| `orders.csv` | Commandes | `order_id, customer_id, product_id, quantity, amount, channel, order_ts` |
| `web_events.jsonl` | Flux d'événements web (1 JSON/ligne) | `event_id, customer_id, event_type, channel, ts` |

### Quelques imperfections volontaires

Pour que les TPs d'ETL et de nettoyage soient réalistes, le jeu contient des
**défauts maîtrisés** : environ 2 % des commandes ont un `amount` manquant
(vide). À vous de les détecter et de les traiter : comme dans la vraie vie.

## Volumétrie

Avec `--scale 1` : ~200 clients, 60 produits, 2 000 commandes, 5 000
événements. C'est **petit** (le « Big » Data commence bien plus haut !), mais
suffisant pour apprendre les méthodes. Augmentez `--scale` pour observer
l'impact sur les temps de calcul et comprendre pourquoi le distribué devient
nécessaire à grande échelle.
