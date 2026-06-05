TP6 — Mini Stream Processor IoT (Streaming + Windows + Watermark)
📌 Objectif

Ce projet implémente un pipeline de traitement de données streaming IoT en Python pur (sans Kafka ni Flink).
Il simule un système inspiré des architectures Big Data temps réel avec :

🔄 ingestion d’événements en flux
🪟 fenêtres temporelles (tumbling windows)
⏱ watermark & gestion du retard (lateness)
🧠 état clé (keyed state)
💾 checkpoint & reprise
📊 métriques d’observabilité
🏗️ Architecture du projet
seance5-pipeline/
├── src/
│   ├── events.py          # Dataclass Event + parsing ISO → epoch
│   ├── source.py          # Générateur de flux (EventSource)
│   ├── processor.py       # StreamProcessor (state + windows + watermark)
│   ├── sink.py            # Export CSV / JSON / report
│   ├── checkpoint.py      # Save & restore state
│   ├── metrics.py         # Monitoring streaming (throughput, backlog…)
│   ├── main.py            # Orchestration pipeline
├── data/
│   └── events.json       # Données d’entrée
├── outputs/
│   ├── aggregates.csv
│   ├── late_events.json
│   ├── dropped_events.json
│   └── run_report.json
├── logs/
├── checkpoints/
└── README.md
⚙️ Configuration
WINDOW_SIZE_SECONDS = 60
ALLOWED_LATENESS_SECONDS = 120
CHECKPOINT_INTERVAL_SECONDS = 10
QUEUE_MAXSIZE = 50
WATERMARK_MARGIN_SECONDS = 5
RUN_DURATION_SECONDS = 30
🚀 Comment exécuter
1. Lancer le pipeline
python -m src.main

ou

python src/main.py
🔄 Fonctionnement global
1. Source (EventSource)
Lit les événements JSON
Les envoie dans une queue
Simule un flux temps réel (delay)
2. Processor (StreamProcessor)

Il gère :

🪟 Fenêtres temporelles
Tumbling windows de 60 secondes
clé = (sensor_id, window_start)
⏱ Watermark
watermark = max_event_time - margin
Sert à détecter les événements en retard
📉 Lateness policy
Accepté si retard ≤ 120s
Sinon :
❌ dropped_events
3. State management (Keyed State)

Pour chaque fenêtre :

count
sum_temp
sum_humidity
min_temp
max_temp
4. Checkpointing

Toutes les 10 secondes :

sauvegarde de :
watermark
état des fenêtres
progression du pipeline

📁 fichier :

checkpoints/state.json
5. Sink (Export)

À la fin :

📊 CSV
outputs/aggregates.csv

Contient :

agrégats par (sensor_id, window)
⚠️ JSON
late_events.json
dropped_events.json
📈 Rapport global
run_report.json

Contient :

events_processed
late count
dropped count
throughput (evt/s)
durée du run
📊 Observabilité

Le module metrics affiche :

backlog queue
throughput (evt/sec)
latence moyenne
late events
dropped events
taille du state

Exemple :

[METRICS] elapsed=12.3s | processed=120 | throughput=9.8 evt/s |
avg_latency=0.42s | backlog=15 | late=2 | dropped=1 | state_keys=8
⚠️ Gestion des cas spéciaux
🔴 Event trop ancien
evt-011 → DROPPED (too-late)
🟠 Event hors ordre
accepté mais marqué late
❌ Valeur invalide
soil_moisture = "N/A" → None
🧠 Concepts appris

✔ Streaming processing
✔ Tumbling windows
✔ Event time vs processing time
✔ Watermarking
✔ Lateness handling
✔ Keyed state
✔ Checkpoint & recovery
✔ Backpressure (queue maxsize)
✔ Observability metrics

📌 Résultat attendu
Windows correctement agrégées par capteur
Events tardifs détectés
Events trop vieux supprimés
Checkpoint fonctionnel
CSV + JSON générés
Monitoring temps réel actif
💡 Améliorations possibles
Ajouter Kafka-like partitioning
Ajouter sliding windows
Ajouter exactly-once semantics
Remplacer queue par asyncio stream
Dashboard Grafana-like