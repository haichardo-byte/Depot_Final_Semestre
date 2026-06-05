"""
Pipeline ETL – Station Météo & Irrigation
Version simple et claire
"""

import pandas as pd
import numpy as np
import logging
import os
from datetime import datetime

# ============================================================
# CONFIGURATION
# ============================================================
CONFIG = {
    "input_path": "data/raw/meteo_brut.csv",
    "output_clean": "outputs/meteo_clean.csv",
    "output_features": "outputs/meteo_features.csv",
    "output_report": "outputs/quality_report.txt",
    "log_file": "logs/pipeline.log",
    "date_format": "%Y-%m-%d",
    "temp_min": -40,
    "temp_max": 60,
    "humidity_min": 0,
    "humidity_max": 100,
    "irrigation_map": {"ON": "ON", "OFF": "OFF", "OUI": "ON", "NON": "OFF"},
}

logger = logging.getLogger("pipeline")

# ============================================================
# LOGGING
# ============================================================
def setup_logging(log_file):
    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file, mode="w", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

# ============================================================
# EXTRACT
# ============================================================
def extract(filepath):
    try:
        df = pd.read_csv(filepath)
        logger.info(f"EXTRACT : {df.shape[0]} lignes, {df.shape[1]} colonnes")
        return df
    except FileNotFoundError:
        logger.error("Fichier introuvable !")
        raise

# ============================================================
# TRANSFORM
# ============================================================
def transform(df, config):

    df = df.copy()
    n_initial = len(df)
    logger.info("TRANSFORM : début")

    # -------- Harmonisation station --------
    df["station"] = df["station"].str.strip().str.upper()

    # -------- Harmonisation irrigation --------
    df["irrigation"] = (
        df["irrigation"]
        .str.strip()
        .str.upper()
        .map(config["irrigation_map"])
    )

    # -------- Conversion numériques --------
    num_cols = ["temperature", "humidity", "rain_mm", "wind_kmh"]
    for col in num_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # -------- Parsing dates --------
    df["date"] = pd.to_datetime(
        df["date"],
        format=config["date_format"],
        errors="coerce"
    )

    # -------- Suppression doublons --------
    before = len(df)
    df = df.drop_duplicates()
    logger.info(f"Doublons supprimés : {before - len(df)}")

    # -------- Valeurs hors domaine --------
    df.loc[
        (df["temperature"] < config["temp_min"]) |
        (df["temperature"] > config["temp_max"]),
        "temperature"
    ] = np.nan

    df.loc[
        (df["humidity"] < config["humidity_min"]) |
        (df["humidity"] > config["humidity_max"]),
        "humidity"
    ] = np.nan

    # -------- Outliers vent (détection simple IQR) --------
    q1 = df["wind_kmh"].quantile(0.25)
    q3 = df["wind_kmh"].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers = ((df["wind_kmh"] < lower) |
                (df["wind_kmh"] > upper)).sum()

    # On conserve le vent à 150 km/h (possible tempête)
    logger.info(f"Outliers vent détectés (conservés) : {outliers}")

    # -------- Suppression lignes sans date --------
    before = len(df)
    df = df.dropna(subset=["date"])
    logger.info(f"Lignes supprimées (date manquante) : {before - len(df)}")

    # -------- Imputation --------

    # temperature → médiane par station
    df["temperature"] = df["temperature"].fillna(
        df.groupby("station")["temperature"].transform("median")
    )

    # humidity → médiane globale
    df["humidity"] = df["humidity"].fillna(
        df["humidity"].median()
    )

    # rain_mm → 0
    df["rain_mm"] = df["rain_mm"].fillna(0.0)

    logger.info(f"TRANSFORM : fin ({len(df)} lignes conservées sur {n_initial})")

    return df

# ============================================================
# QUALITY REPORT
# ============================================================
def quality_report(df_raw, df_clean, filepath):

    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    lines = []
    lines.append("=" * 50)
    lines.append("RAPPORT DE QUALITÉ")
    lines.append(f"Généré le : {datetime.now()}")
    lines.append("=" * 50)
    lines.append("")

    lines.append(f"Lignes en entrée : {len(df_raw)}")
    lines.append(f"Lignes en sortie : {len(df_clean)}")
    lines.append(f"Doublons supprimés : {df_raw.duplicated().sum()}")
    lines.append("")

    lines.append("Missing values (RAW) :")
    for col in df_raw.columns:
        lines.append(f"{col} : {df_raw[col].isna().sum()}")

    lines.append("")
    lines.append("Statistiques (CLEAN) :")
    lines.append(df_clean.describe().to_string())

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    logger.info("Rapport qualité exporté")

# ============================================================
# FEATURES
# ============================================================
def build_features(df):

    df = df.copy()

    df["jour_semaine"] = df["date"].dt.dayofweek

    df["temp_classe"] = pd.cut(
        df["temperature"],
        bins=[-100, 15, 25, 100],
        labels=["froid", "tempéré", "chaud"]
    )

    df["irrigation_bin"] = (df["irrigation"] == "ON").astype(int)

    df["heat_index"] = df["temperature"] + 0.5 * df["humidity"]

    df["besoin_arrosage"] = np.where(
        (df["rain_mm"] == 0) & (df["temperature"] > 25),
        1,
        0
    )

    logger.info("Features créées")

    return df

# ============================================================
# LOAD
# ============================================================
def load(df_clean, df_features, config):

    os.makedirs("outputs", exist_ok=True)

    df_clean.to_csv(config["output_clean"], index=False)
    df_features.to_csv(config["output_features"], index=False)

    logger.info("Fichiers exportés")

# ============================================================
# MAIN
# ============================================================
def main():

    setup_logging(CONFIG["log_file"])
    logger.info("DÉMARRAGE DU PIPELINE")

    df_raw = extract(CONFIG["input_path"])
    df_clean = transform(df_raw, CONFIG)

    quality_report(df_raw, df_clean, CONFIG["output_report"])

    df_features = build_features(df_clean)

    load(df_clean, df_features, CONFIG)

    # Assertions
    assert df_clean["temperature"].isna().sum() == 0
    assert df_clean["date"].isna().sum() == 0
    assert set(df_clean["irrigation"].unique()) <= {"ON", "OFF"}

    logger.info("PIPELINE TERMINÉ")

if __name__ == "__main__":
    main()