# 📋 STRUCTURE ET RÉSUMÉ DU PROJET

## 🎯 Objectif du projet

Prédire la **Value-at-Risk (VaR) à 95%** du S&P 500 en utilisant un **réseau LSTM** avec une **perte quantile (Pinball Loss)**.

**Applications** :
- Gestion des risques financiers
- Allocation d'actifs
- Conformité réglementaire (Bâle III)

---

## 📂 Arborescence complète du projet

```
RiskVar/
│
├── 📄 FICHIERS RACINE
├── main.py                    # 🚀 Script principal (exécuter celui-ci!)
├── config.py                  # ⚙️ Configuration du projet
├── requirements.txt           # 📦 Dépendances Python
├── .gitignore                 # 🔒 Fichiers à ignorer (Git)
│
├── 📄 DOCUMENTATION
├── README.md                  # 📖 Documentation complète
├── QUICKSTART.md              # ⚡ Démarrage en 5 minutes
├── ADVANCED_CONFIG.md         # 🔧 Configuration avancée
└── STRUCTURE.md               # 📋 Ce fichier
│
├── 📁 src/ (CODE SOURCE)
│   ├── __init__.py            # Package Python
│   ├── preprocessing.py       # 🔧 Téléchargement & prétraitement
│   └── model.py               # 🧠 Entraînement & évaluation LSTM
│
├── 📁 data/ (DONNÉES - AUTO-GÉNÉRÉ)
│   └── sp500_preprocessed.npz # 💾 Données prétraitées (X, y)
│
├── 📁 artifacts/ (ARTEFACTS - AUTO-GÉNÉRÉ)
│   ├── config.json            # 📄 Configuration JSON
│   └── scaler.pkl             # 📊 Scaler RobustScaler
│
├── 📁 models/ (MODÈLES - AUTO-GÉNÉRÉ)
│   └── lstm_var95_best.keras  # 🏆 Meilleur modèle entraîné
│
└── 📁 reports/ (RÉSULTATS - AUTO-GÉNÉRÉ)
    ├── preds_var95_quantile.csv     # 📊 Prédictions (date, loss, var, violations)
    ├── metrics_var95_quantile.json  # 📈 Métriques & test de Kupiec
    ├── training_loss.png            # 📉 Courbes d'apprentissage
    ├── var95_backtest.png           # 📊 Backtesting complet
    ├── violations.png               # ⚠️ Dates des violations
    └── data_visualization.png       # 📊 EDA initiale
```

---

## 🔄 Pipeline d'exécution

```
┌─────────────────────────────────────────────────────────┐
│ 1️⃣ PRÉTRAITEMENT (preprocessing.py)                     │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ① Télécharger données S&P 500 (yfinance)              │
│     └─ TICKER: ^GSPC | Période: 2010-2025              │
│                                                          │
│  ② Feature Engineering                                 │
│     ├─ Rendements (log-returns)                         │
│     ├─ Volatilités (5d, 20d, 60d)                       │
│     ├─ Moyennes mobiles                                 │
│     ├─ Momentum                                         │
│     ├─ RSI (14)                                         │
│     └─ Bandes de Bollinger                              │
│                                                          │
│  ③ Normalisation (RobustScaler)                         │
│     └─ Robuste aux outliers financiers                  │
│                                                          │
│  ④ Création séquences LSTM                             │
│     └─ WINDOW=30, HORIZON=1                             │
│                                                          │
│  ⑤ Splits: Train(≤2019) | Val(2020-22) | Test(2023+)  │
│                                                          │
│  ⑥ Sauvegarde                                           │
│     ├─ data/sp500_preprocessed.npz                      │
│     ├─ artifacts/scaler.pkl                             │
│     └─ artifacts/config.json                            │
│                                                          │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│ 2️⃣ ENTRAÎNEMENT MODÈLE (model.py)                      │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ① Charger données prétraitées                          │
│                                                          │
│  ② Construire LSTM Quantile                            │
│     ├─ LSTM(64, return_sequences=True)                  │
│     ├─ Dropout(0.2)                                     │
│     ├─ LSTM(32)                                         │
│     └─ Dense(1) avec Pinball Loss (α=0.05)              │
│                                                          │
│  ③ Callbacks                                            │
│     ├─ EarlyStopping (patience=10)                      │
│     ├─ ReduceLROnPlateau (patience=5)                   │
│     └─ ModelCheckpoint (meilleur modèle)                │
│                                                          │
│  ④ Entraînement                                         │
│     └─ 100 epochs | batch_size=64 | LR=1e-3             │
│                                                          │
│  ⑤ Prédictions                                          │
│     ├─ Train, Val, Test                                 │
│     └─ Y_pred ≈ 5e percentile des pertes                │
│                                                          │
│  ⑥ Backtesting (Kupiec Test)                           │
│     ├─ Violations = Perte > VaR_pred                    │
│     ├─ Coverage ratio observé                           │
│     └─ Test statistique LR_POF                          │
│                                                          │
│  ⑦ Génération rapports                                  │
│     ├─ reports/preds_var95_quantile.csv                │
│     ├─ reports/metrics_var95_quantile.json             │
│     ├─ reports/training_loss.png                       │
│     ├─ reports/var95_backtest.png                      │
│     └─ reports/violations.png                          │
│                                                          │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│ 3️⃣ ANALYSE RÉSULTATS                                   │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ✅ Regarder les graphiques                             │
│  ✅ Lire les métriques JSON                             │
│  ✅ Interpréter le test de Kupiec                       │
│  ✅ Itérer si nécessaire                                │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 🚀 Comment utiliser

### Cas 1 : Lancer tout (recommandé pour débuter)
```bash
python main.py --step all
```
Durée : 30-60 min

### Cas 2 : Seulement prétraitement
```bash
python main.py --step preprocessing
```
Durée : 2-5 min

### Cas 3 : Seulement modèle (données déjà prêtes)
```bash
python main.py --step model --skip-preprocessing
```
Durée : 10-30 min

---

## 📊 Interprétation des résultats

### Fichier CSV principal
| Colonne | Signification | Plage |
|---------|---------------|-------|
| `date` | Date de la prédiction | YYYY-MM-DD |
| `loss_real` | Perte réelle observée | > 0 |
| `var_pred` | VaR prédite (5e percentile) | > 0 |
| `violation` | 1 = perte > VaR, 0 sinon | {0, 1} |

**Exemple** :
```csv
date,loss_real,var_pred,violation
2023-01-03,0.005234,0.007821,0       ← OK (perte < VaR)
2023-01-04,0.009123,0.006542,1       ← VIOLATION (perte > VaR)
```

### Fichier JSON de métriques

| Métrique | Signification | Interprétation |
|----------|---------------|-----------------|
| `coverage` | Proportion de violations | **Cible : 0.05 (5%)** |
| `LR_POF` | Statistique du test Kupiec | **Cible : < 3.841** |
| `kupiec_pass` | Modèle bien calibré? | `true` = ✅ Excellent |
| `n_violations` | Nombre de violations | Dépend du `total_obs` |
| `rmse_test` | Erreur quadratique moyenne | Proche de 0 = meilleur |

**Interprétation du test de Kupiec** :
- **LR_POF < 3.841** → ✅ **PASS** : Modèle bien calibré (95% confiance)
- **LR_POF > 3.841** → ❌ **FAIL** : Modèle mal calibré, à investiguer

---

## 🔑 Concepts clés

### Value-at-Risk (VaR 95%)
Perte maximale attendue sur 1 jour avec 95% de confiance.
En autres termes : Le 5e percentile de la distribution des pertes.

### Quantile Regression
Au lieu de prédire la moyenne (E[Y]), on prédit le quantile α.
Utilise la **Pinball Loss** : $\rho_\alpha(u) = u(\alpha - \mathbf{1}_{u<0})$

### Kupiec POF Test
Test statistique pour valider le calibrage VaR.
$H_0$ : Coverage = α

### LSTM (Long Short-Term Memory)
Réseau de neurones pour séries temporelles.
Capture les dépendances long-terme mieux que RNN simple.

---

## ⚙️ Paramètres clés du projet

| Paramètre | Valeur | Rôle |
|-----------|--------|------|
| `TICKER` | `^GSPC` | S&P 500 |
| `WINDOW` | 30 | Fenêtre temporelle LSTM |
| `HORIZON` | 1 | Prédiction pour demain |
| `ALPHA` | 0.05 | VaR 95% |
| `BATCH_SIZE` | 64 | Taille batch entraînement |
| `EPOCHS` | 100 | Nombre d'epochs max |
| `LEARNING_RATE` | 1e-3 | Taux d'apprentissage |

---

## 📚 Fichiers à comprendre

### 1. `src/preprocessing.py`
- Télécharge données yfinance
- Crée 11 features techniques
- Normalise avec RobustScaler
- Crée séquences LSTM (30 jours)
- Divise en train/val/test
- Sauvegarde en `.npz`

### 2. `src/model.py`
- Charge données prétraitées
- Construït LSTM 2 couches
- Entraîne avec Pinball Loss
- Utilise EarlyStopping + ReduceLR
- Prédit sur test set
- Effectue test de Kupiec
- Génère 3 graphiques + 2 fichiers de résultats

### 3. `main.py`
- Orchestre l'exécution
- Gère les arguments CLI
- Affiche progression avec symboles
- Résume les résultats finaux

---

## 🐛 Dépannage rapide

| Erreur | Cause | Solution |
|--------|-------|----------|
| `No module named 'tensorflow'` | Dépendances non installées | `pip install -r requirements.txt` |
| `FileNotFoundError: sp500_preprocessed.npz` | Données non prétraitées | `python main.py --step preprocessing` |
| `CUDA not available` | GPU non disponible | Normal, utilisera CPU |
| `MemoryError` | Pas assez de RAM | Réduire `batch_size` (64 → 32) |

---

## 📈 Prochaines étapes

1. ✅ Lancez le pipeline : `python main.py --step all`
2. 📊 Consultez `reports/var95_backtest.png`
3. 📄 Lisez `reports/metrics_var95_quantile.json`
4. 🔧 Ajustez paramètres si nécessaire (voir `ADVANCED_CONFIG.md`)
5. 🚀 Réentraînez et comparez résultats

---

**Version** : 1.0.0 | **Mis à jour** : 30 décembre 2025
