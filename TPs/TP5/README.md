TP5 – Mini Pipeline Asynchrone d’Ingestion IoT
Description

Ce TP a pour objectif de concevoir un pipeline asynchrone complet simulant l’ingestion de données IoT dans un environnement Big Data.

Des producteurs génèrent des mesures de capteurs sous forme de rafales (bursts), une file de messages assure le découplage entre production et consommation, des workers valident les données et les stockent, tandis qu’un système de retry et de dead-letter queue gère les erreurs.

Le pipeline est instrumenté avec des métriques permettant de suivre les performances, la latence, le débit et l’état du backlog en temps réel.

Objectifs
Comprendre l’architecture d’un pipeline événementiel.
Utiliser les threads Python pour exécuter plusieurs tâches simultanément.
Implémenter une file de messages avec gestion de la backpressure.
Développer des producteurs et consommateurs concurrents.
Mettre en place un système de retry et de dead-letter queue.
Collecter des métriques d’observabilité.
Produire des agrégations statistiques sur les données validées.
Structure du projet
seance5-pipeline/
├── src/
│   ├── __init__.py
│   ├── messages.py
│   ├── producers.py
│   ├── workers.py
│   ├── metrics.py
│   ├── storage.py
│   ├── pipeline.py
│   └── main.py
├── logs/
│   └── pipeline.log
├── outputs/
│   ├── valid_readings.csv
│   └── dead_letters.json
└── README.md
Technologies utilisées
Python 3
Threading
Queue
Dataclasses
Logging
CSV
JSON
UUID
Statistics
Architecture du pipeline
Producteurs
      │
      ▼
┌──────────────┐
│ Main Queue   │
└──────────────┘
      │
      ▼
┌──────────────┐
│   Workers    │
└──────────────┘
      │
 ┌────┴────┐
 ▼         ▼
Valide   Invalide
 │          │
 ▼          ▼
Storage   Retry
 │          │
 ▼          ▼
CSV       DLQ
Composants principaux
EventMessage

Représente un événement transporté dans le pipeline.

Contient :

msg_id
msg_type
payload
created_at
attempts
max_attempts

Fonctionnalités :

sérialisation JSON
gestion automatique des retries
Producteurs

Les producteurs simulent des capteurs IoT.

Caractéristiques :

génération par rafales (bursts)
production concurrente
environ 10 % de données invalides
simulation de charge importante

Exemple de données produites :

{
  "sensor_id": "sensor-A1",
  "metric": "temperature",
  "value": 22.4
}
Queue et Backpressure

Le pipeline utilise :

Queue(maxsize=50)

La taille limitée permet de reproduire un scénario réel de congestion.

Lorsque la file est pleine :

le producteur attend jusqu’à 2 secondes
le message peut être abandonné
un événement est enregistré dans les logs
Workers

Les workers consomment les messages de manière concurrente.

Responsabilités :

validation métier
calcul de la latence
écriture dans le stockage
gestion des erreurs
réinjection des messages en retry

Deux workers sont exécutés simultanément.

Validation métier

Les plages autorisées sont :

Métrique	Valeurs acceptées
temperature	-20 à 60
humidity	0 à 100
luminosity	0 à 2000

Exemples de données invalides :

température = -999
humidité négative
luminosité hors plage
Retry

Lorsqu’un message échoue :

compteur attempts incrémenté
retour dans la queue
nouvelle tentative

Maximum :

3 tentatives
Dead-Letter Queue

Après épuisement des tentatives :

dead_letter_queue

Le message est considéré définitivement invalide.

Les messages rejetés sont sauvegardés dans :

outputs/dead_letters.json
Stockage

Les messages valides sont enregistrés dans :

outputs/valid_readings.csv

Format :

msg_id	sensor_id	metric	value	timestamp

Le stockage est thread-safe grâce à un verrou (Lock).

Agrégation

Une fois le traitement terminé, les statistiques sont calculées par capteur :

nombre de mesures
moyenne
minimum
maximum

Exemple :

{
  "sensor-A1": {
    "count": 52,
    "mean": 23.8,
    "min": 18.1,
    "max": 31.4
  }
}
Observabilité

Le système collecte plusieurs métriques :

succès
échecs
retries
débit
latence moyenne
backlog

Dashboard affiché toutes les 2 secondes :

[DASHBOARD] backlog=47 | success=89 | fail=2 | retry=11
Interprétation des métriques
Backlog élevé

Indique une congestion du pipeline.

Solutions :

ajouter des workers
ralentir les producteurs
augmenter la taille de la queue
Latence élevée

Les messages attendent trop longtemps avant traitement.

Échecs fréquents

Peuvent indiquer :

données invalides
erreur de validation
bug dans le pipeline
Débit stable

Signe d’un pipeline sain.

Exécution

Depuis la racine du projet :

python -m src.main
Fichiers générés
Logs
logs/pipeline.log

Contient :

activité des producteurs
activité des workers
retries
DLQ
métriques finales
Données valides
outputs/valid_readings.csv

Contient uniquement les messages validés.

Dead Letters
outputs/dead_letters.json

Contient :

messages rejetés
nombre de tentatives effectuées
Vérifications réalisées

À la fin de l’exécution :

au moins un message traité
présence de messages valides
présence de messages invalides
agrégation calculée correctement
arrêt propre des threads
génération des fichiers de sortie
Résultats attendus

Exemple :

Messages traités avec succès : 412
Messages échoués (DLQ)       : 21
Retries effectués           : 38
Débit moyen                 : 45.2 msg/s
Latence moyenne             : 312.4 ms
Compétences mises en œuvre
Programmation concurrente
Producteur / consommateur
Threading Python
Files de messages
Backpressure
Retry & Dead Letter Queue
Observabilité
Traitement de flux de données
Architecture Big Data