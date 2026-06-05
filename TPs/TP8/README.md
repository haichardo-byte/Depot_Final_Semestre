Plateforme distribuée de suivi de commandes et livraisons
🧠 Présentation du projet

Ce projet simule une plateforme distribuée de traitement d’événements logistiques en temps réel pour une startup de livraison.

Le système permet de :

Recevoir des commandes clients via un service synchrone
Transformer ces commandes en événements métier
Les publier dans un broker partitionné simulé
Les consommer via plusieurs consumers parallèles
Stocker les événements de manière partitionnée sur disque
Maintenir des offsets persistants pour assurer la reprise après panne
Afficher des métriques temps réel via un dashboard texte

L’objectif est de reproduire les principes fondamentaux des architectures Big Data modernes (type Kafka-like) en Python pur.

🏗️ Architecture globale

Le système est composé de 6 briques principales :

Service synchrone → réception et validation des commandes
Broker partitionné → stockage en mémoire des événements
Producteur d’événements → génération des événements métier
Consumers parallèles → traitement des événements par groupe
Storage partitionné → persistance sur disque (JSONL)
Offset store → reprise après crash
Dashboard → observabilité temps réel
🔁 Flux de données
1. Création de commande (synchrone)

Client → Service → Validation → Broker → Réponse

2. Traitement événementiel (asynchrone)

Broker → Consumers → Storage + Metrics → Dashboard

3. Reprise après crash

OffsetStore (disque) → Consumers → reprise offset → continuation traitement

⚙️ Décisions techniques
Partitionnement

La clé de partition est : city

✔ garantit regroupement géographique
✔ facilite les analyses locales
❌ risque de hotspot (Casablanca plus chargée)

Alternative : courier_id

✔ meilleure distribution
❌ moins bon pour analyse géographique
Sémantique des offsets
Offset stocké par (consumer_group, partition)
Commit différé (batch)
Reprise exacte après crash
Stockage

Structure :

data/city=<CITY>/events.jsonl
Format JSON Lines
Append-only
Optimisé pour lecture analytique
👥 Acteurs du système
Service Order : reçoit les commandes
Producer : génère les événements métier
Consumers A & B :
A : suivi par ville et statut
B : performance livreurs
Dashboard : observabilité
Broker : orchestration des flux
📊 Consumers
Consumer A
Agrégation par ville
Comptage des statuts
Suivi global des commandes
Consumer B
Suivi par livreur
Taux de réussite
Analyse des échecs
🔐 Contrats de données

Deux contrats principaux :

Order
OrderEvent

Chaque contrat impose :

types stricts
validation métier
sérialisation JSON
désérialisation contrôlée

Erreurs possibles :

champ manquant
type invalide
ville inconnue
montant négatif
💾 Offsets & reprise

Le système garantit :

reprise exacte après crash
absence de retraitement massif
persistance dans offsets/offsets.json

Scénario validé :

traitement partiel
arrêt brutal
redémarrage
reprise au bon offset
📦 Stockage disque

Les événements sont stockés comme suit :

data/
└── city=Fes/
    └── events.jsonl

Chaque ligne contient :

{
  "order_id": "ORD-001",
  "status": "delivered",
  "timestamp": "...",
  "city": "Fes"
}
📈 Dashboard (observabilité)

Indicateurs affichés :

total commandes
livrées
échouées
annulées
taux de succès
activité par ville
activité par livreur
backlog
lag
🔄 Scénarios testés
✔ Scénario nominal
10 commandes
5 cycles complets
vérification cohérence storage + metrics
❌ Scénario erreur
commandes invalides rejetées
aucun événement publié
⚠ Scénario panne
arrêt consumer
reprise offset correcte
🚀 Lancement
python main.py

ou

python main.py --partitions 4 --consumers 2
📌 Points clés appris
Partitionnement distribué
Consumer groups
Offsets et reprise
Idempotence
Pipeline événementiel
Observabilité système
⚠ Limites du système
pas de vrai réseau (simulation locale)
pas de consensus distribué
broker non persistant
pas de replication
🧩 Améliorations possibles
Kafka réel ou Redis Streams
retry avancé + DLQ
scaling horizontal réel
stockage base de données
UI web dashboard