TP7 — Mini Broker Partitionné (IoT Streaming)
🎯 Objectif

Ce TP consiste à construire une simulation complète de système de streaming distribué inspiré de Kafka :

Partitionnement par clé
Broker en mémoire
Consumer group
Offsets avec reprise après crash
Persistance partitionnée sur disque
Observabilité (backlog, lag, throughput)
Simulation de hotspot IoT agricole

Tout est réalisé en Python standard (sans Kafka, sans Spark, sans Flink).

📦 Architecture du projet
project/
│
├── src/
│   ├── main.py
│   ├── events.py
│   ├── partitioner.py
│   ├── broker.py
│   ├── consumers.py
│   ├── offsets.py
│   ├── storage.py
│   ├── metrics.py
│
├── data/
│   └── events.json
│
├── outputs/
│   └── (fichiers JSONL générés)
│
├── state/
│   └── offsets.json
│
├── logs/
│   └── run.log
│
└── README.md
🚀 Fonctionnement global
🔁 Pipeline
Producer → Broker (partitions) → Consumers (group) → Storage + Offsets + Metrics
🧱 Étapes du TP
A — Structure projet
✔ Objectif

Créer les dossiers nécessaires :

outputs/
logs/
state/
data/
✔ Résultat attendu

Arborescence vide mais prête.

B — Event + clé de partition
✔ Objectif

Créer une classe Event :

Données IoT
Méthode partition_key(field)
✔ Fonction clé
event.partition_key("sensor_id")

👉 permet de choisir dynamiquement la clé de routage

C — Partitionneur (hashing)
✔ Objectif

Distribuer les événements uniformément :

partition = hash(key) % N
✔ Résultat

Exemple :

Counter({0: 247, 1: 252, 2: 254, 3: 247})

👉 distribution équilibrée

D — Broker (core mémoire)
✔ Objectif

Créer un broker avec :

partitions = listes
publish()
fetch(partition, offset)
✔ Rôle

Il simule Kafka :

event → partition → list.append()
E — Consumer Group
✔ Objectif
Répartir partitions entre consumers (round-robin)
Chaque consumer :
lit ses partitions
garde un offset local
traite les events
✔ Exemple
C0 → [0, 2]
C1 → [1, 3]
F — Offsets (commit & reprise)
✔ Objectif
Sauvegarder progression des consumers
Mode :
memory update
commit disk toutes les N events
✔ Résultat
{
  "agri-stats": {
    "0": 142,
    "1": 321,
    "2": 140,
    "3": 138
  }
}
G — Storage partitionné
✔ Objectif

Écrire les events dans :

outputs/date=YYYY-MM-DD/site=XXX/partition=N/events.jsonl
✔ Résultat

Chaque event est stocké ligne par ligne :

{"event_id":"e-001", ...}
H — Reprise après crash
✔ Objectif

Tester :

Ctrl + C
python -m src.main --resume
✔ Résultat attendu
offsets restaurés
pas de duplication massive
reprise propre
I — Observabilité
📊 Métriques suivies
backlog (par partition)
lag total
throughput (events/sec)
activité consumers
✔ Exemple log
[metrics]
backlog={0:3,1:42,2:1,3:0}
lag=46
throughput={C0:18.3,C1:17.9}
🔄 Bonus — Rebalancing

Après ajout d’un consumer :

old=[C0,C1]
new=[C0,C1,C2]

👉 redistribution automatique des partitions

▶️ Lancement
Mode standard
python -m src.main --partitions 4 --consumers 2 --duration 30
Plus de parallélisme
python -m src.main --consumers 4
Hotspot simulation
--key-field sensor_id
📈 Résultat final attendu
Logs
[C0] assigned partitions: [0,2]
[C1] assigned partitions: [1,3]

[metrics] backlog={...} lag=59 throughput={...}
Offsets
Persistés dans state/offsets.json
Mis à jour en continu
Storage
outputs/
└── date=2026-04-20/
    └── site=SITE-01/
        └── partition=0/events.jsonl
🧠 Ce que tu apprends avec ce TP
Comment fonctionne Kafka en interne
Partitionnement par clé
Consumer group
Offset commit strategy
Fault tolerance (recovery)
Observabilité streaming
⚠️ Points importants (très demandés en exam)
❌ Pas de duplication massive après restart
❌ Pas de perte d’events
❌ Offsets persistés correctement
❌ Partition stable via hash
❌ Consumer parallèle sans conflit
❌ Storage organisé par clé