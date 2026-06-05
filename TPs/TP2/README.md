Service d’ingestion IoT Big Data
🧠 Objectif du TP

Ce projet implémente la base logicielle d’un service d’ingestion IoT pour une plateforme agricole intelligente.

Le système simule la réception de données provenant de capteurs (température, humidité, irrigation, etc.), puis :

valide les données
structure les messages
détecte les anomalies
trace les événements via logs sécurisés
retourne une réponse d’ingestion

👉 Aucun réseau réel n’est utilisé : tout est simulé localement.

🏗️ Architecture

Le projet est organisé en 3 modules :

seance2_ingestion/
├── models.py        # Contrats de données (DTO)
├── validators.py    # Moteur de validation
├── main.py          # Pipeline d’ingestion + logs
└── data/            # Données optionnelles
📊 Pipeline de traitement
Réception des readings
Validation (règles métier)
Construction d’objets typés (SensorReading)
Agrégation des erreurs
Génération d’une réponse (IngestResponse)
Logging sécurisé
🔐 Sécurité & logging

Le système garantit :

Masquage des clés API
Nettoyage des entrées log
Traçabilité via request_id
Aucun champ sensible exposé
⚙️ Règles de validation
Champs obligatoires
timestamp
site_id
sensor_id
Plages valides
Champ	Min	Max
temperature_c	-50	60
humidity_pct	0	100
soil_moisture	0	1
irrigation_l_min	0	50
Règle de cohérence
Si pump_status == "on" alors irrigation_l_min > 0
🚨 Types d’erreurs
MISSING_FIELD → champ absent
OUT_OF_RANGE → valeur invalide
CONSISTENCY_ERROR → incohérence métier
BUILD_ERROR → erreur de construction objet
📦 Format des données

Chaque capteur envoie :

{
  "timestamp": "...",
  "site_id": "...",
  "sensor_id": "...",
  "temperature_c": 22.5,
  "humidity_pct": 65.0,
  "soil_moisture": 0.42,
  "pump_status": "off",
  "irrigation_l_min": 0.0
}
▶️ Exécution
python main.py
📈 Résultat attendu
Readings valides → ACCEPTÉS
Readings invalides → erreurs détaillées
Sortie JSON structurée
Logs propres et traçables
🧪 Tests intégrés

Le système vérifie automatiquement :

Sérialisation aller-retour
Validation des champs vides
Détection des valeurs hors plage
Masquage des clés API
🧠 Concepts appris
Data contracts (dataclasses)
Validation multi-niveaux
Design de pipeline ingestion
Logging sécurisé
Sérialisation JSON robuste