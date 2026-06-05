# TP3 – Mini service d'ingestion IoT sur sockets TCP

## Description

Ce TP consiste à développer un mini service distribué d’ingestion de données IoT dans un contexte agricole. Les capteurs envoient des mesures (température, humidité, pluie, irrigation, vent) vers un serveur central via TCP.

Le serveur reçoit les données au format NDJSON, les valide selon des règles métier strictes, puis renvoie un bilan détaillé contenant les mesures acceptées, rejetées et les erreurs détectées.

---

## Objectifs

* Mettre en place une architecture client/serveur en TCP
* Implémenter un protocole de communication basé sur NDJSON
* Définir des modèles de données structurés (dataclasses)
* Valider des données IoT selon des règles métier
* Gérer les erreurs réseau et de parsing
* Implémenter un système de logging complet
* Tester le pipeline avec un jeu de données simulées

---

## Structure du projet

```text id="tp2_structure"
seance3_ingestion/
├── src/
│   ├── __init__.py
│   ├── models.py
│   ├── validators.py
│   ├── protocol.py
│   ├── server.py
│   └── client.py
├── data/
│   └── sample_readings.json
├── logs/
├── outputs/
└── main_demo.py
```

---

## Technologies utilisées

* Python 3
* Sockets TCP
* JSON / NDJSON
* Dataclasses
* Logging
* argparse
* datetime

---

## Installation

Créer un environnement virtuel :

```bash id="venv_tp2"
python -m venv .venv
```

Activer l’environnement :

### Windows

```bash id="win_tp2"
.venv\Scripts\activate
```

### Linux / macOS

```bash id="linux_tp2"
source .venv/bin/activate
```

Installer les dépendances :

```bash id="pip_tp2"
pip install -r requirements.txt
```

---

## Exécution du projet

### 1. Vérifications rapides

```bash id="demo_tp2"
python main_demo.py
```

Permet de tester :

* encode/décode du protocole
* validation des lectures
* détection d’erreurs
* structure du message NDJSON

---

### 2. Lancer le serveur

```bash id="server_tp2"
python -m src.server --port 9000
```

Le serveur :

* écoute sur TCP
* reçoit une requête NDJSON
* valide les données
* renvoie une réponse structurée

---

### 3. Lancer le client

```bash id="client_tp2"
python -m src.client --port 9000 --data data/sample_readings.json
```

Le client :

* charge les données JSON
* construit une requête d’ingestion
* envoie au serveur
* affiche le résultat formaté

---

## Protocole de communication

Le système utilise un protocole basé sur NDJSON :

* Chaque message est un JSON sur une seule ligne
* Encodé en UTF-8
* Terminé par un `\n`

Structure d’un message :

```json id="proto_tp2"
{
  "version": "v1",
  "type": "ingest_request",
  "request_id": "...",
  "sent_at": "...",
  "payload": {}
}
```

---

## Validation des données

Les règles métier appliquées :

* `sensor_id` obligatoire
* `value` doit être numérique
* Température : [-50, 60]
* Humidité : [0, 100]
* Pluie ≥ 0
* Timestamp ISO 8601 valide
* Cohérence pompe / irrigation
* Détection des valeurs aberrantes

Les erreurs sont encapsulées dans des objets :

* `ValidationError(sensor_id, field, message)`

---

## Fonctionnement du serveur

Le serveur :

* écoute en boucle les connexions TCP
* lit un message complet NDJSON
* désérialise en `IngestRequest`
* valide chaque lecture
* construit une réponse `IngestResponse`
* renvoie les résultats au client

---

## Fonctionnement du client

Le client :

* charge un fichier JSON de capteurs
* construit une requête d’ingestion
* envoie au serveur via socket TCP
* affiche un résumé :

  * nombre de mesures acceptées
  * nombre de mesures rejetées
  * liste des erreurs

---

## Logging

Le système enregistre :

* connexions client
* request_id
* erreurs de validation
* résultats de traitement
* temps de traitement

Les logs sont stockés dans :

```text id="log_tp2"
logs/
```

---

## Résultat attendu

Exemple de sortie :

* 5 mesures acceptées
* 5 mesures rejetées
* erreurs détaillées par capteur
* temps de traitement en millisecondes

---

## Difficultés rencontrées

* Gestion du flux TCP (lecture partielle des messages)
* Synchronisation client/serveur
* Validation robuste des données hétérogènes
* Gestion des erreurs de parsing JSON
* Définition d’un protocole NDJSON fiable

---

## Améliorations possibles

* Passage en multi-threading côté serveur
* Ajout d’une base de données (SQLite / PostgreSQL)
* API REST en complément du TCP
* Dashboard de monitoring des capteurs
* Authentification des clients IoT

---
