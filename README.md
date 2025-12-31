# 🎯 RiskVaR - Prédiction de Value-at-Risk (S&P 500)

Projet de **Deep Learning** pour la prédiction de la Value-at-Risk (VaR) à 95% du S&P 500 en utilisant des réseaux LSTM.

## 📋 Table des matières

- [Présentation](#présentation)
- [Installation](#installation)
- [Configuration](#configuration)
- [Utilisation](#utilisation)
- [Structure du projet](#structure-du-projet)
- [Résultats](#résultats)

## 📊 Présentation

### Objectif
Prédire la Value-at-Risk (VaR) à 95% du S&P 500 pour estimer le risque de marché. Le projet utilise :
- **LSTM (Long Short-Term Memory)** : Réseau de neurones pour capturer les dépendances temporelles
- **Quantile Regression** : Pinball Loss pour prédire directement le 5e percentile des pertes

### Données
- **Ticker** : `^GSPC` (S&P 500)
- **Période** : 2010-01-01 à 2025-01-01
- **Fréquence** : Quotidienne (close prices et volumes)
- **Train/Val/Test** : 2010-2019 / 2020-2022 / 2023-2025

### Caractéristiques (Features)
1. `return` - Rendement logarithmique
2. `vol_5`, `vol_20`, `vol_60` - Volatilité roulante multi-horizons
3. `mean_5`, `mean_20` - Rendements moyens roulants
4. `RSI` - Relative Strength Index (14 périodes)
5. `boll_b` - Bande de Bollinger %B
6. `momentum_5`, `momentum_20` - Momentum de prix
7. `volume_change` - Changement de volume

## ⚙️ Installation

### Prérequis
- **Python 3.9+** (3.10 ou 3.11 recommandé)
- **pip** ou **conda**

### Étape 1 : Cloner/Créer le projet
```bash
cd c:\Users\mahdi\Desktop\RiskVar
```

### Étape 2 : Créer un environnement virtuel (Recommandé)

**Avec venv (Windows)**
```bash
python -m venv venv
venv\Scripts\activate
```

**Avec Anaconda**
```bash
conda create -n riskvar python=3.10
conda activate riskvar
```

### Étape 3 : Installer les dépendances
```bash
pip install -r requirements.txt
```

## 🚀 Utilisation

### Mode 1 : Pipeline complet (Prétraitement + Entraînement)

```bash
python main.py --step all
```

### Mode 2 : Prétraitement uniquement

```bash
python main.py --step preprocessing
```

### Mode 3 : Entraînement uniquement (données existantes)

```bash
python main.py --step model --skip-preprocessing
```

### Mode 3 : Scripts individuels

**Prétraitement**
```bash
python src/preprocessing.py
```

**Modèle**
```bash
python src/model.py
```

## 📁 Structure du projet

```
RiskVar/
├── main.py                      # Script principal d'exécution
├── config.py                    # Configuration du projet
├── requirements.txt             # Dépendances Python
├── README.md                    # Ce fichier
│
├── src/
│   ├── preprocessing.py         # Pipeline de prétraitement
│   └── model.py                 # Entraînement et évaluation LSTM
│
├── data/                        # Données prétraitées (auto-généré)
│   └── sp500_preprocessed.npz   # Données en .npz
│
├── artifacts/                   # Modèles et configurations (auto-généré)
│   ├── config.json              # Configuration du projet
│   └── scaler.pkl               # Scaler RobustScaler
│
├── models/                      # Modèles entraînés (auto-généré)
│   └── lstm_var95_best.keras    # Meilleur modèle LSTM
│
└── reports/                     # Résultats et visualisations (auto-généré)
    ├── preds_var95_quantile.csv # Prédictions (date, loss, var, violations)
    ├── metrics_var95_quantile.json # Métriques et test de Kupiec
    ├── training_loss.png        # Courbes d'apprentissage
    ├── var95_backtest.png       # Backtesting VaR
    └── violations.png           # Graphique des violations
```

## 📊 Résultats et Sorties

### Fichiers générés

#### 1. **reports/preds_var95_quantile.csv**
Table avec colonnes :
- `date` : Date de prédiction
- `loss_real` : Perte réelle observée
- `var_pred` : VaR prédite (5e percentile)
- `violation` : 1 si perte > VaR, 0 sinon

#### 2. **reports/metrics_var95_quantile.json**
```json
{
  "coverage": 0.047,           # Proportion de violations observées
  "LR_POF": 1.234,            # Statistique du test de Kupiec
  "kupiec_pass": true,         # PASS si < 3.841 (95% confiance)
  "alpha": 0.05,              # Niveau de risque cible
  "n_violations": 5,          # Nombre de violations
  "total_obs": 106,           # Total d'observations
  "r2_test": 0.321,          # R² de test
  "rmse_test": 0.0145,       # RMSE de test
  "mae_test": 0.0089         # MAE de test
}
```

#### 3. **Graphiques**
- `training_loss.png` : Courbes d'apprentissage (train/validation)
- `var95_backtest.png` : Série temporelle VaR vs pertes réelles
- `violations.png` : Dates des violations VaR
- `data_visualization.png` : EDA initiale

### Interprétation des résultats

#### Test de Kupiec (POF - Proportion of Failures)
- **LR_POF < 3.841** ✅ : Modèle bien calibré (95% de confiance)
- **LR_POF > 3.841** ❌ : Modèle mal calibré (rejette l'hypothèse nulle)

#### Coverage ratio
- **Cible** : α = 5% (pour VaR 95%)
- **Observation** : Proportion réelle de violations
- **Idéal** : Proche de 5%

## 🔧 Configuration personnalisée

Modifier [src/preprocessing.py](src/preprocessing.py) ou [src/model.py](src/model.py) :

```python
# Configuration au début du fichier
TICKER = "^GSPC"           # Ticker Yahoo Finance
START = "2010-01-01"       # Date de début
END = "2025-01-01"         # Date de fin
WINDOW = 30                # Fenêtre temporelle
ALPHA = 0.05               # Niveau VaR (5% pour VaR95%)
```

## 📦 Dépendances principales

| Paquet | Version | Utilité |
|--------|---------|---------|
| `numpy` | ≥1.24 | Calculs numériques |
| `pandas` | ≥2.0 | Manipulation de données |
| `yfinance` | ≥0.2.32 | Téléchargement données financières |
| `scikit-learn` | ≥1.3 | RobustScaler, métriques |
| `tensorflow` | ≥2.13 | Framework deep learning |
| `matplotlib` | ≥3.7 | Visualisation |
| `joblib` | ≥1.3 | Sérialisation objets |

## 🐛 Dépannage

### Erreur : "Data file not found"
```
Solution: Exécutez d'abord le prétraitement
python main.py --step preprocessing
```

### Erreur : "CUDA not available" (GPU)
```
Normal si pas de GPU. TensorFlow basculera sur CPU automatiquement.
Pour accélérer: Installer tensorflow-gpu (optionnel)
```

### Erreur : "No module named 'tensorflow'"
```
Solution: Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

### Mémoire insuffisante lors de l'entraînement
```
Réduire batch_size dans src/model.py:
batch_size=32  # au lieu de 64
```

## 📚 Références

### Méthodologie
- **Quantile Regression** : Koenker & Bassett (1978)
- **Pinball Loss** : Taylor (2000) - "Quantile Regression for Extremes"
- **Kupiec Test** : Kupiec (1995) - "Techniques for Verifying the Accuracy of Risk Measurement Models"

### Articles utilisés
- LSTMs pour séries temporelles financières : Hochreiter & Schmidhuber (1997)
- VaR et Expected Shortfall : McNeil et al. (2015)

## 📞 Support

Pour toute question ou problème :
1. Consultez les logs d'exécution
2. Vérifiez la structure des répertoires
3. Assurez-vous que les dépendances sont correctement installées

## 📝 Licence

Projet personnel - Libre d'utilisation

---

**Mis à jour** : 30 décembre 2025  
**Version** : 1.0.0
# Value-at-risk-prediction
