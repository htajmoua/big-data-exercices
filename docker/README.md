# Services Docker (TPs « réels » optionnels)

Ce dossier fournit un `docker-compose.yml` qui démarre de **vrais services
distribués** pour les TPs avancés. Il est **100 % optionnel** : toute la
formation peut se suivre avec la version locale en Python (PySpark local,
DuckDB, simulation de flux). Cette variante permet de toucher du doigt les
vrais outils du marché.

## Prérequis

- [Docker](https://docs.docker.com/get-docker/) et Docker Compose installés.
- ~2 Go de RAM disponibles.

## Services inclus

| Service | Rôle | Accès |
|---------|------|-------|
| **Redpanda** | Broker compatible **Kafka** (streaming) | `localhost:9092` |
| **Redpanda Console** | Interface web pour explorer les topics | http://localhost:8080 |
| **MinIO** | Stockage objet compatible **S3** (data lake / HDFS) | API `localhost:9000`, console http://localhost:9001 |

Identifiants MinIO par défaut : `minioadmin` / `minioadmin`.

## Démarrer / arrêter

```bash
cd docker
docker compose up -d      # démarre en arrière-plan
docker compose ps         # vérifie l'état
docker compose logs -f    # suit les logs
docker compose down       # arrête
docker compose down -v    # arrête + efface les données (remise à zéro)
```

## Vérification rapide

Une fois démarré :

- Ouvrez http://localhost:8080 → vous devez voir la console Redpanda (Kafka).
- Ouvrez http://localhost:9001 → connectez-vous à MinIO et créez un *bucket*.

Les notebooks de TP indiquent à chaque fois s'ils utilisent la version locale
(par défaut) ou la version Docker, et comment basculer de l'une à l'autre.
