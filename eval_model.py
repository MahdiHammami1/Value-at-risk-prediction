#!/usr/bin/env python3
"""Quick evaluation script to test the best saved model"""

import numpy as np
import json
import joblib
from pathlib import Path
from tensorflow.keras.models import load_model
from tensorflow.keras import backend as K
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "sp500_preprocessed.npz"
ARTI_DIR = BASE_DIR / "artifacts"
SAVE_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"

# Define custom loss for deserialization
def quantile_loss(alpha=0.05):
    """Pinball loss for quantile regression"""
    def loss(y_true, y_pred):
        y_pred = K.maximum(y_pred, 1e-6)
        error = y_true - y_pred
        return K.mean(K.maximum(alpha * error, (alpha - 1) * error))
    return loss

print("="*60)
print("📊 EVALUATING BEST MODEL")
print("="*60)

# Load data
print("\n📥 Loading data...")
data = np.load(DATA_PATH)
X_test = data['X_test']
y_test = data['y_test']
print(f"✅ Test data loaded: {X_test.shape}")

# Load best model
model_path = SAVE_DIR / "lstm_var95_best.keras"
print(f"\n🔍 Loading model from {model_path}")
model = load_model(model_path, custom_objects={'loss': quantile_loss()})

# Make predictions
print("\n🎯 Making predictions...")
y_pred = model.predict(X_test, verbose=0)
y_pred = y_pred.flatten()

print(f"Predictions shape: {y_pred.shape}")
print(f"Predictions min/max: {y_pred.min():.6f} / {y_pred.max():.6f}")
print(f"Predictions mean: {y_pred.mean():.6f}, std: {y_pred.std():.6f}")
print(f"Test values min/max: {y_test.min():.6f} / {y_test.max():.6f}")
print(f"Test values mean: {y_test.mean():.6f}, std: {y_test.std():.6f}")

# Load denormalization params
norm_params = joblib.load(ARTI_DIR / "loss_norm_params.pkl")
loss_min = norm_params['min']
loss_range = norm_params['range']

print(f"\n📍 Denormalization params: min={loss_min:.4f}, range={loss_range:.4f}")

# Denormalize predictions
y_pred_denorm = y_pred * loss_range + loss_min
y_test_denorm = y_test * loss_range + loss_min

print(f"\n✅ Denormalized predictions:")
print(f"   Min/Max: {y_pred_denorm.min():.6f} / {y_pred_denorm.max():.6f}")
print(f"   Mean: {y_pred_denorm.mean():.6f}, Std: {y_pred_denorm.std():.6f}")

# Calculate metrics
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

mse_denorm = mean_squared_error(y_test_denorm, y_pred_denorm)
rmse_denorm = np.sqrt(mse_denorm)
mae_denorm = mean_absolute_error(y_test_denorm, y_pred_denorm)
r2_denorm = r2_score(y_test_denorm, y_pred_denorm)

print(f"\n📈 METRICS (Normalized):")
print(f"   MSE:  {mse:.6f}")
print(f"   RMSE: {rmse:.6f}")
print(f"   MAE:  {mae:.6f}")
print(f"   R²:   {r2:.6f}")

print(f"\n📈 METRICS (Denormalized):")
print(f"   MSE:  {mse_denorm:.6f}")
print(f"   RMSE: {rmse_denorm:.6f}")
print(f"   MAE:  {mae_denorm:.6f}")
print(f"   R²:   {r2_denorm:.6f}")

# Kupiec POF test (VaR @ 95%)
alpha = 0.05  # 5% threshold (95% VaR)
violations = np.sum(y_test_denorm > y_pred_denorm)
coverage = violations / len(y_test_denorm)

print(f"\n🎯 KUPIEC POF TEST (α={alpha}):")
print(f"   Total test samples: {len(y_test_denorm)}")
print(f"   Violations: {violations}")
print(f"   Coverage: {coverage:.2%}")
print(f"   Target: ~{alpha:.1%}")
print(f"   Status: {'✓ PASS' if abs(coverage - alpha) < 0.1 else '✗ FAIL'}")

# Save results
results = {
    'model_path': str(model_path),
    'test_size': int(len(y_test_denorm)),
    'metrics': {
        'mse_norm': float(mse),
        'rmse_norm': float(rmse),
        'mae_norm': float(mae),
        'r2_norm': float(r2),
        'mse_denorm': float(mse_denorm),
        'rmse_denorm': float(rmse_denorm),
        'mae_denorm': float(mae_denorm),
        'r2_denorm': float(r2_denorm),
    },
    'kupiec': {
        'violations': int(violations),
        'coverage': float(coverage),
        'target': float(alpha),
        'pass': bool(abs(coverage - alpha) < 0.1)
    },
    'predictions': {
        'min': float(y_pred_denorm.min()),
        'max': float(y_pred_denorm.max()),
        'mean': float(y_pred_denorm.mean()),
        'std': float(y_pred_denorm.std())
    }
}

result_file = REPORT_DIR / "evaluation_results.json"
with open(result_file, 'w') as f:
    json.dump(results, f, indent=2)

print(f"\n💾 Results saved to {result_file}")
print("="*60)
