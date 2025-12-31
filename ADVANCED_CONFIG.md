# 🔧 GUIDE DE CONFIGURATION AVANCÉE

## Modifier les paramètres du projet

### 1. Configuration de base

Éditez `src/preprocessing.py` (lignes 1-15) :

```python
TICKER = "^GSPC"           # Ticker Yahoo Finance (ex: BZ=F pour pétrole)
START = "2010-01-01"       # Date de début
END = "2025-01-01"         # Date de fin
WINDOW = 30                # Longueur des séquences LSTM (plus grand = meilleure mémoire)
HORIZON = 1                # Horizon de prédiction (1 = demain)
FEATURES = [...]           # Liste des features utilisées
ALPHA = 0.05               # Niveau VaR (0.05 = VaR 95%, 0.01 = VaR 99%)
```

### 2. Configuration du modèle LSTM

Éditez `src/model.py` (fonction `build_quantile_lstm`) :

```python
def build_quantile_lstm(window=WINDOW, n_features=N_FEATURES):
    model = Sequential([
        LSTM(64, return_sequences=True, input_shape=(window, n_features)),  # 64 neurons
        Dropout(0.2),  # 20% dropout
        LSTM(32),      # 32 neurons
        Dense(1)
    ])
```

**Paramètres à ajuster** :
- `64` → Nombre de neurones LSTM (augmenter = plus de capacité, mais plus lent)
- `0.2` → Taux de dropout (augmenter = moins de surapprentissage)
- `32` → Deuxième couche LSTM
- `learning_rate=1e-3` → Taux d'apprentissage (1e-4 plus stable, 1e-2 plus rapide)

### 3. Hyperparamètres d'entraînement

Éditez `src/model.py` (fonction `fit`) :

```python
history = model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=100,           # Nombre d'epochs (augmenter pour mieux apprendre)
    batch_size=64,        # Taille du batch (32 si mémoire limitée)
    callbacks=callbacks,
    verbose=1
)
```

**Paramètres à ajuster** :
- `epochs=100` → Nombre d'epochs (100-300 recommandé)
- `batch_size=64` → 32 si GPU limité, 128 si GPU puissant
- `learning_rate=1e-3` → 1e-4 pour plus de stabilité, 1e-2 pour convergence rapide

### 4. Callbacks (arrêt anticipé, réduction LR)

```python
EarlyStopping(
    monitor="val_loss",      # Métrique à surveiller
    patience=10,             # Patience avant arrêt (augmenter = plus d'epochs)
    restore_best_weights=True
)

ReduceLROnPlateau(
    monitor="val_loss",
    factor=0.5,              # Réduire LR de 50%
    patience=5               # Attendre 5 epochs sans amélioration
)
```

### 5. Splits train/val/test

Éditez `src/preprocessing.py` :

```python
train = df[:'2019'].copy()           # Train jusqu'à 2019
val = df['2020':'2022'].copy()       # Validation 2020-2022
test = df['2023':].copy()            # Test 2023+
```

---

## 🎯 Scénarios d'optimisation

### Scénario 1 : Modèle plus robuste (préférer la stabilité)

```python
# LSTM
LSTM(32, return_sequences=True)  # Moins de neurones
Dropout(0.3)                      # Plus de dropout
LSTM(16)
Dense(1)

# Training
epochs=150
batch_size=32
learning_rate=1e-4
patience=15
```

### Scénario 2 : Modèle plus rapide (haute performance)

```python
# LSTM
LSTM(128, return_sequences=True)  # Plus de neurones
Dropout(0.1)                      # Moins de dropout
LSTM(64)
Dense(1)

# Training
epochs=50
batch_size=128
learning_rate=1e-2
patience=5
```

### Scénario 3 : Modèle équilibré (recommandé)

```python
# LSTM
LSTM(64, return_sequences=True)  # Configuration actuelle
Dropout(0.2)
LSTM(32)
Dense(1)

# Training
epochs=100
batch_size=64
learning_rate=1e-3
patience=10
```

---

## 📊 Métriques à optimiser

### Pour améliorer le calibrage VaR
- ✅ **Kupiec LR_POF** < 3.841 (statistique du test)
- ✅ **Coverage** proche de 5% (pour VaR 95%)

### Pour améliorer les performances générales
- ✅ **MAE** - Mean Absolute Error (proche de 0)
- ✅ **RMSE** - Root Mean Squared Error
- ✅ **R²** - Coefficient de détermination

---

## 🔍 Diagnostique des problèmes courants

### Modèle overfitté (Training loss baisse, Val loss augmente)

**Solutions** :
- Augmenter dropout (0.2 → 0.3 ou 0.4)
- Réduire neurones LSTM (64 → 32)
- Ajouter L1/L2 regularization
- Augmenter epochs de EarlyStopping

### Modèle underfitté (Perte d'entraînement toujours élevée)

**Solutions** :
- Augmenter neurones LSTM (64 → 128)
- Réduire dropout (0.2 → 0.1)
- Réduire learning rate (1e-3 → 1e-4)
- Augmenter epochs

### Coverage VaR mauvaise (trop/pas assez de violations)

**Solutions** :
- Ajuster `ALPHA` (0.05 → 0.01 ou 0.10)
- Changer la fenêtre temporelle `WINDOW`
- Ajouter/retirer des features
- Réentraîner plus longtemps (plus d'epochs)

---

## 🚀 Commandes utiles

### Tester rapidement avec moins de données

Modifier `src/preprocessing.py` :
```python
END = "2023-01-01"  # Moins de données = test plus rapide
```

### Exécuter sur GPU (TensorFlow)

```python
# En haut de src/model.py, ajouter :
import tensorflow as tf
print("GPUs:", tf.config.list_physical_devices('GPU'))
```

### Sauvegarder le meilleur modèle

Le modèle est automatiquement sauvegardé dans `models/lstm_var95_best.keras`

### Charger un modèle sauvegardé

```python
from tensorflow.keras.models import load_model

model = load_model(
    "models/lstm_var95_best.keras",
    custom_objects={"loss": pinball_loss(0.05)}
)
```

---

## 📈 Améliorations futures suggérées

1. **Ensemble methods** : Combiner LSTM avec d'autres modèles
2. **Attention mechanisms** : Ajouter des couches Attention
3. **Features exogènes** : VIX, rendements obligataires, etc.
4. **Régularisation** : L1/L2, Batch Normalization
5. **Backtesting avancé** : Tests de Kupiec et Christoffersen

---

**Besoin d'aide ?** Consultez le [README.md](README.md) ou relancez le pipeline.
