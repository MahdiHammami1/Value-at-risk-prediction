# Configuration file for RiskVaR project
# This file stores general configuration

import os
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports"
SRC_DIR = PROJECT_ROOT / "src"

# Ensure directories exist
for directory in [DATA_DIR, ARTIFACTS_DIR, MODELS_DIR, REPORTS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Model configuration
MODEL_CONFIG = {
    "ticker": "^GSPC",
    "start_date": "2010-01-01",
    "end_date": "2025-01-01",
    "window": 30,
    "horizon": 1,
    "alpha": 0.05,  # VaR 95%
    "random_seed": 42
}

# Training configuration
TRAINING_CONFIG = {
    "batch_size": 32,        # Increased from 16 to reduce gradient noise and allow learning
    "epochs": 40,
    "learning_rate": 0.01,   # Kept at 0.01
    "early_stopping_patience": 30,
    "reduce_lr_patience": 10
}
