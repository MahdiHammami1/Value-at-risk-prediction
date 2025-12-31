# ============================
#  DATA PREPARATION PIPELINE (LOCAL VERSION)
# ============================

import numpy as np
import pandas as pd
import yfinance as yf
import json
import joblib
import os
from sklearn.preprocessing import RobustScaler
from pathlib import Path

# Configurer matplotlib avant l'import
import matplotlib
matplotlib.use('Agg')  # Backend sans affichage
import matplotlib.pyplot as plt

# ---- Configuration ----
TICKER = "^GSPC"
START = "2010-01-01"
END = "2025-01-01"
WINDOW = 30  # Fenêtre réduite pour plus de réactivité
HORIZON = 1
FEATURES = ["return", "vol_5", "vol_20", "vol_60", "mean_5", "mean_20", 
            "RSI", "boll_b", "momentum_5", "momentum_20", "volume_change"]
ALPHA = 0.05

# ---- Persistent folders (Local) ----
BASE_DIR = Path(__file__).parent.parent
OUT_DIR = BASE_DIR / "data"
ARTI_DIR = BASE_DIR / "artifacts"

OUT_DIR.mkdir(parents=True, exist_ok=True)
ARTI_DIR.mkdir(parents=True, exist_ok=True)

print(f"📁 Output directory: {OUT_DIR}")
print(f"📁 Artifacts directory: {ARTI_DIR}")

# ============================
# DOWNLOAD DATA
# ============================

print("📥 Downloading S&P 500 data...")
try:
    df_raw = yf.download(TICKER, start=START, end=END)
    df = df_raw[['Close', 'Volume']].copy()
    df.columns = ['price', 'volume']
    df = df.dropna()
    print(f"✅ Downloaded {len(df)} days of data")
except Exception as e:
    print(f"❌ Error downloading data: {e}")
    raise

# ============================
# FEATURE ENGINEERING
# ============================

print("🔧 Engineering features...")

# Returns et Loss
df['return'] = np.log(df['price'] / df['price'].shift(1))
df['loss'] = np.abs(df['return']) * 1000  # Scale by 1000 to expand output range (avoid collapse)

# Volatilités multiples échelles
df['vol_5'] = df['return'].rolling(5).std()
df['vol_20'] = df['return'].rolling(20).std()
df['vol_60'] = df['return'].rolling(60).std()

# Moyennes mobiles
df['mean_5'] = df['return'].rolling(5).mean()
df['mean_20'] = df['return'].rolling(20).mean()

# Momentum
df['momentum_5'] = df['price'].pct_change(5)
df['momentum_20'] = df['price'].pct_change(20)

# Volume change (avec clip pour éviter les valeurs extrêmes)
df['volume_change'] = df['volume'].pct_change().clip(-5, 5)

# RSI(14)
delta = df['return'].diff()
gain = delta.clip(lower=0).rolling(14).mean()
loss_rsi = (-delta.clip(upper=0)).rolling(14).mean()
rs = gain / (loss_rsi + 1e-10)
df['RSI'] = 100 - (100 / (1 + rs))

# Bollinger %B (avec protection contre division par zéro)
ma20 = df['price'].rolling(20).mean()
std20 = df['price'].rolling(20).std()
denominator = 4 * std20
denominator = denominator.replace(0, 1e-10)  # Remplacer les 0 par une petite valeur
df['boll_b'] = (df['price'] - (ma20 - 2*std20)) / denominator
df['boll_b'] = df['boll_b'].clip(-3, 3)  # Limiter les valeurs extrêmes

# Supprimer les NaN et les valeurs infinies
df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna().copy()

# Vérifier qu'il n'y a plus de valeurs infinies
print(f"✅ Features created. Final shape: {df.shape}")
print(f"📅 Date range: {df.index[0]} to {df.index[-1]}")

# Vérifier les valeurs infinies dans les features
inf_check = np.isinf(df[FEATURES]).any()
if inf_check.any():
    print(f"⚠️ Warning: Infinite values found in {inf_check[inf_check].index.tolist()}")
    # Remplacer par NaN puis supprimer
    df[FEATURES] = df[FEATURES].replace([np.inf, -np.inf], np.nan)
    df = df.dropna()
    print(f"✅ Fixed. New shape: {df.shape}")

# Afficher les statistiques des features
print("\n📊 Feature Statistics:")
print(df[FEATURES].describe())

# Vérifier les valeurs problématiques
for feat in FEATURES:
    n_inf = np.isinf(df[feat]).sum()
    n_nan = df[feat].isna().sum()
    if n_inf > 0 or n_nan > 0:
        print(f"⚠️ {feat}: {n_inf} inf, {n_nan} NaN")

# ============================
# SPLITS
# ============================

train = df[:'2019'].copy()
val = df['2020':'2022'].copy()
test = df['2023':].copy()

print(f"\n✅ Splits: Train={len(train)} | Val={len(val)} | Test={len(test)}")

# ============================
# NORMALIZATION (RobustScaler)
# ============================

# RobustScaler est plus résistant aux outliers que StandardScaler
scaler = RobustScaler().fit(train[FEATURES])

def transform(block):
    out = block.copy()
    out[FEATURES] = scaler.transform(block[FEATURES])
    return out

train_n = transform(train)
val_n = transform(val)
test_n = transform(test)

print("✅ Features normalized with RobustScaler")

# ============================
# TARGETS - KEEP AT ORIGINAL SCALE FOR QUANTILE REGRESSION
# ============================
# Pinball loss works best with targets at original scale (not normalized)
# This allows the model to learn appropriate quantile thresholds

loss_min = train_n['loss'].min()
loss_max = train_n['loss'].max()
loss_range = loss_max - loss_min

# Store params for reference but don't normalize targets
loss_norm_params = {'min': loss_min, 'max': loss_max, 'range': loss_range}
print(f"✅ Target range: min={loss_min:.4f}, max={loss_max:.4f}, range={loss_range:.4f}")
print("   (targets kept at original scale for Pinball loss)")

# ============================
# SEQUENTIAL WINDOWS
# ============================

def make_sequences(df_block, features, target='loss', window=WINDOW, horizon=HORIZON):
    X, y, dates = [], [], []
    vals = df_block[features].values
    tgt = df_block[target].values
    idx = df_block.index
    
    for i in range(window, len(df_block) - horizon + 1):
        X.append(vals[i-window:i, :])
        y.append(tgt[i + horizon - 1])
        dates.append(idx[i + horizon - 1])
    
    return np.array(X), np.array(y), np.array(dates)

X_train, y_train, d_train = make_sequences(train_n, FEATURES)
X_val, y_val, d_val = make_sequences(val_n, FEATURES)
X_test, y_test, d_test = make_sequences(test_n, FEATURES)

print("\n✅ Sequences created:")
print(f"X_train: {X_train.shape} | y_train: {y_train.shape}")
print(f"X_val:   {X_val.shape}   | y_val:   {y_val.shape}")
print(f"X_test:  {X_test.shape}  | y_test:  {y_test.shape}")

# Vérifier la distribution de y
print("\n📊 Target (Loss) Statistics:")
print(f"Train - Mean: {y_train.mean():.6f}, Std: {y_train.std():.6f}")
print(f"Val   - Mean: {y_val.mean():.6f}, Std: {y_val.std():.6f}")
print(f"Test  - Mean: {y_test.mean():.6f}, Std: {y_test.std():.6f}")

# ============================
# SAVE
# ============================

np.savez(
    OUT_DIR / "sp500_preprocessed.npz",
    X_train=X_train, y_train=y_train, dates_train=d_train,
    X_val=X_val, y_val=y_val, dates_val=d_val,
    X_test=X_test, y_test=y_test, dates_test=d_test
)

joblib.dump(scaler, ARTI_DIR / "scaler.pkl")

# Save loss normalization params for denormalization
joblib.dump(loss_norm_params, ARTI_DIR / "loss_norm_params.pkl")

config = {
    "ticker": TICKER,
    "start": START,
    "end": END,
    "WINDOW": WINDOW,
    "HORIZON": HORIZON,
    "FEATURES": FEATURES,
    "ALPHA": ALPHA,
    "scaler_type": "RobustScaler",
    "loss_norm_params": loss_norm_params,
    "splits": {
        "train": "<=2019-12-31",
        "val": "2020-01-01..2022-12-31",
        "test": ">=2023-01-01"
    }
}

with open(ARTI_DIR / "config.json", "w") as f:
    json.dump(config, f, indent=2)

print("\n✅ Files saved successfully!")

# ============================
# VISUALIZATION
# ============================

fig, axes = plt.subplots(3, 1, figsize=(14, 10))

# Pertes
axes[0].plot(df.index, df['loss'], alpha=0.7, linewidth=0.8)
axes[0].axvline(train.index[-1], color='red', linestyle='--', alpha=0.5)
axes[0].axvline(val.index[-1], color='orange', linestyle='--', alpha=0.5)
axes[0].set_title('S&P 500 Daily Losses')
axes[0].set_ylabel('Loss')
axes[0].grid(True, alpha=0.3)

# Volatilité
axes[1].plot(df.index, df['vol_20'], label='Vol 20d', linewidth=1)
axes[1].plot(df.index, df['vol_60'], label='Vol 60d', linewidth=1)
axes[1].axvline(train.index[-1], color='red', linestyle='--', alpha=0.5)
axes[1].axvline(val.index[-1], color='orange', linestyle='--', alpha=0.5)
axes[1].set_title('Rolling Volatility')
axes[1].set_ylabel('Volatility')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

# RSI
axes[2].plot(df.index, df['RSI'], color='purple', linewidth=0.8)
axes[2].axhline(70, color='red', linestyle='--', alpha=0.5, label='Overbought')
axes[2].axhline(30, color='green', linestyle='--', alpha=0.5, label='Oversold')
axes[2].axvline(train.index[-1], color='red', linestyle='--', alpha=0.5)
axes[2].axvline(val.index[-1], color='orange', linestyle='--', alpha=0.5)
axes[2].set_title('RSI Indicator')
axes[2].set_ylabel('RSI')
axes[2].set_xlabel('Date')
axes[2].legend()
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(OUT_DIR / "data_visualization.png", dpi=100, bbox_inches='tight')
print("\n📊 Visualization saved to: data/data_visualization.png")
plt.close()

print("\n🎯 Preprocessing complete!")
