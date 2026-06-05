# TP1 – Pipeline ETL : Station Météo & Irrigation

## Description

Ce TP a pour objectif de concevoir un pipeline ETL (Extract, Transform, Load) complet permettant de nettoyer, transformer et enrichir des données météorologiques issues de capteurs agricoles.

Les données brutes contiennent plusieurs anomalies de qualité (doublons, valeurs manquantes, erreurs de saisie, formats incohérents et valeurs aberrantes) qui doivent être corrigées avant leur exploitation par les agronomes.

Le pipeline produit :

* Un dataset nettoyé
* Un dataset enrichi par des features
* Un rapport de qualité
* Un fichier de logs retraçant toutes les opérations effectuées

---

## Objectifs

* Mettre en place une structure de projet professionnelle.
* Implémenter un pipeline ETL robuste.
* Détecter et corriger les problèmes de qualité des données.
* Générer un rapport de qualité automatisé.
* Réaliser du feature engineering vectorisé avec Pandas et NumPy.
* Exporter les résultats dans des fichiers CSV.

---

## Structure du projet

```text
TP1/
├── README.md
├── src/
│   └── pipeline.py
├── data/
│   └── raw/
│       └── meteo_brut.csv
├── outputs/
│   ├── meteo_clean.csv
│   ├── meteo_features.csv
│   └── quality_report.txt
├── logs/
│   └── pipeline.log
└── requirements.txt
```

---

## Technologies utilisées

* Python 3
* Pandas
* NumPy
* Logging
* CSV

---

## Installation

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activation :

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

---

## Exécution

Depuis la racine du projet :

```bash
python src/pipeline.py
```

---

## Étapes du pipeline

### 1. Extract

* Lecture du fichier CSV brut.
* Gestion des erreurs avec `FileNotFoundError`.
* Journalisation du nombre de lignes et colonnes chargées.

### 2. Transform

Nettoyage des données :

* Harmonisation des noms de stations.
* Normalisation des valeurs d'irrigation.
* Conversion des types numériques.
* Conversion des dates.
* Suppression des doublons.
* Détection des valeurs invalides.
* Détection des outliers.
* Imputation des données manquantes.

### 3. Quality Report

Génération automatique d'un rapport contenant :

* Nombre de lignes avant/après nettoyage.
* Taux de données manquantes.
* Nombre de doublons supprimés.
* Outliers détectés.
* Statistiques descriptives.

### 4. Feature Engineering

Création de nouvelles variables :

* `jour_semaine`
* `temp_classe`
* `irrigation_bin`
* `heat_index`
* `besoin_arrosage`

Toutes les transformations sont réalisées sans boucle ni `apply()`.

### 5. Load

Export des résultats :

* `meteo_clean.csv`
* `meteo_features.csv`

---

## Problèmes de qualité traités

| Problème                             | Action                                      |
| ------------------------------------ | ------------------------------------------- |
| Doublons                             | Suppression                                 |
| Température texte ("vingt")          | Conversion en NaN puis imputation           |
| Température aberrante (999°C)        | Remplacement par NaN puis imputation        |
| Humidité négative                    | Remplacement par NaN puis imputation        |
| Date invalide                        | Suppression de la ligne                     |
| Date manquante                       | Suppression de la ligne                     |
| Pluie manquante                      | Imputation à 0                              |
| Station en minuscules                | Normalisation                               |
| Irrigation incohérente (OUI/OFF/off) | Standardisation                             |
| Vent extrême                         | Détection IQR et justification dans le code |

---

## Résultats générés

### Dataset nettoyé

```text
outputs/meteo_clean.csv
```

Contient uniquement les données corrigées et validées.

### Dataset enrichi

```text
outputs/meteo_features.csv
```

Contient les données nettoyées ainsi que les nouvelles features.

### Rapport qualité

```text
outputs/quality_report.txt
```

Résumé complet des opérations de nettoyage.

### Journal d'exécution

```text
logs/pipeline.log
```

Historique détaillé du pipeline.

---

## Vérifications réalisées

* Aucune date manquante.
* Aucune température manquante.
* Humidité comprise entre 0 et 100.
* Irrigation limitée à ON/OFF.
* Aucun doublon.
* Features correctement générées.


