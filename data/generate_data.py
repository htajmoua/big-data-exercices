"""Génère le jeu de données « fil rouge » de la formation : un mini e-commerce.

Tout est synthétique et reproductible (graine fixée). Aucune donnée
personnelle réelle n'est utilisée — Faker produit des identités fictives.

Sorties (dans le dossier ``data/``) :

- ``customers.csv``   : clients (id, nom, ville, date d'inscription, segment…)
- ``products.csv``    : catalogue produits (id, nom, catégorie, prix)
- ``orders.csv``      : commandes (client, produit, quantité, date, montant)
- ``web_events.jsonl``: flux d'événements web (une ligne JSON par événement),
                        utilisé pour les TPs de streaming

Usage :

    python data/generate_data.py            # tailles par défaut
    python data/generate_data.py --scale 5  # 5× plus de lignes
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

from faker import Faker

HERE = Path(__file__).resolve().parent

CATEGORIES = {
    "Électronique": (50, 1500),
    "Maison": (10, 400),
    "Mode": (15, 250),
    "Sport": (20, 600),
    "Livres": (5, 60),
    "Beauté": (8, 120),
}

CITIES = [
    "Paris", "Lyon", "Marseille", "Toulouse", "Bordeaux",
    "Lille", "Nantes", "Strasbourg", "Nice", "Rennes",
]

CHANNELS = ["web", "mobile", "store"]
EVENT_TYPES = ["page_view", "add_to_cart", "purchase", "search", "login"]


def build(scale: int, seed: int = 0) -> None:
    fake = Faker("fr_FR")
    Faker.seed(seed)
    random.seed(seed)

    n_customers = 200 * scale
    n_products = 60 * scale
    n_orders = 2000 * scale
    n_events = 5000 * scale

    start = datetime(2024, 1, 1)

    # --- Clients -----------------------------------------------------------
    customers = []
    for cid in range(1, n_customers + 1):
        signup = start + timedelta(days=random.randint(0, 540))
        customers.append({
            "customer_id": cid,
            "name": fake.name(),
            "city": random.choice(CITIES),
            "age": random.randint(18, 75),
            "signup_date": signup.date().isoformat(),
            "segment": random.choices(
                ["nouveau", "régulier", "VIP"], weights=[5, 3, 1]
            )[0],
        })
    _write_csv(HERE / "customers.csv", customers)

    # --- Produits ----------------------------------------------------------
    products = []
    for pid in range(1, n_products + 1):
        cat = random.choice(list(CATEGORIES))
        low, high = CATEGORIES[cat]
        price = round(random.uniform(low, high), 2)
        products.append({
            "product_id": pid,
            "product_name": f"{cat[:3].upper()}-{fake.word().capitalize()}-{pid}",
            "category": cat,
            "unit_price": price,
        })
    _write_csv(HERE / "products.csv", products)

    # --- Commandes ---------------------------------------------------------
    orders = []
    for oid in range(1, n_orders + 1):
        cust = random.choice(customers)
        prod = random.choice(products)
        qty = random.randint(1, 5)
        # Un peu de bruit : ~2 % de montants manquants (pour l'ETL/nettoyage)
        amount = round(prod["unit_price"] * qty, 2)
        order_date = start + timedelta(
            days=random.randint(0, 545),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
        )
        orders.append({
            "order_id": oid,
            "customer_id": cust["customer_id"],
            "product_id": prod["product_id"],
            "quantity": qty,
            "amount": "" if random.random() < 0.02 else amount,
            "channel": random.choice(CHANNELS),
            "order_ts": order_date.isoformat(timespec="seconds"),
        })
    _write_csv(HERE / "orders.csv", orders)

    # --- Événements web (pour le streaming) --------------------------------
    events_path = HERE / "web_events.jsonl"
    with events_path.open("w", encoding="utf-8") as f:
        for eid in range(1, n_events + 1):
            cust = random.choice(customers)
            ts = start + timedelta(
                days=random.randint(0, 545), seconds=random.randint(0, 86399)
            )
            event = {
                "event_id": eid,
                "customer_id": cust["customer_id"],
                "event_type": random.choices(
                    EVENT_TYPES, weights=[10, 3, 1, 4, 2]
                )[0],
                "channel": random.choice(CHANNELS),
                "ts": ts.isoformat(timespec="seconds"),
            }
            f.write(json.dumps(event, ensure_ascii=False) + "\n")

    print(f"Données générées (scale={scale}) dans {HERE} :")
    print(f"  customers.csv   : {n_customers} lignes")
    print(f"  products.csv    : {n_products} lignes")
    print(f"  orders.csv      : {n_orders} lignes")
    print(f"  web_events.jsonl: {n_events} lignes")


def _write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scale", type=int, default=1, help="facteur multiplicatif de taille"
    )
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    build(args.scale, args.seed)
