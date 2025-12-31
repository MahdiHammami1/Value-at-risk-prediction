# 🚀 DÉMARRAGE RAPIDE - RiskVaR

## ⚡ 5 minutes pour commencer

### 1️⃣ Activer l'environnement Python

**Windows (cmd ou PowerShell)**
```bash
venv\Scripts\activate
```

**ou avec Anaconda**
```bash
conda activate riskvar
```

### 2️⃣ Installer les dépendances

```bash
pip install -r requirements.txt
```

⏱️ **Durée** : 5-10 minutes selon votre connexion

### 3️⃣ Lancer le pipeline complet

```bash
python main.py --step all
```

Cela exécutera automatiquement :
- ✅ **Étape 1** : Téléchargement et prétraitement des données S&P 500
- ✅ **Étape 2** : Entraînement du modèle LSTM
- ✅ **Étape 3** : Backtesting et génération des rapports

⏱️ **Durée** : 10-30 minutes (GPU) ou 30-60 minutes (CPU)

### 4️⃣ Consulter les résultats

Après l'exécution, trouvez vos résultats dans :

```
reports/
├── preds_var95_quantile.csv      ← Prédictions détaillées
├── metrics_var95_quantile.json   ← Statistiques du modèle
├── training_loss.png             ← Courbes d'apprentissage
├── var95_backtest.png            ← Graphique principal
└── violations.png                ← Violations VaR
```

---

## 📊 Comprendre les résultats

### Le fichier CSV principal
```csv
date,loss_real,var_pred,violation
2023-01-03,0.005234,0.007821,0
2023-01-04,0.009123,0.006542,1    ← VIOLATION!
2023-01-05,0.003421,0.007234,0
```

### Le fichier JSON de métriques
```json
{
  "coverage": 0.047,        ← 4.7% violations (cible: 5%)
  "LR_POF": 1.234,         ← Test de Kupiec
  "kupiec_pass": true,      ← ✅ Modèle bien calibré!
  "n_violations": 5,
  "total_obs": 106
}
```

---

## 🎯 Cas d'usage courants

### Exécuter UNIQUEMENT le prétraitement
```bash
python main.py --step preprocessing
```

### Entraîner UNIQUEMENT le modèle (données déjà prétraitées)
```bash
python main.py --step model --skip-preprocessing
```

### Lancer un script individuellement
```bash
# Seulement le prétraitement
python src/preprocessing.py

# Seulement le modèle
python src/model.py
```

---

## 🔍 Dépannage rapide

| Problème | Solution |
|----------|----------|
| `ModuleNotFoundError: No module named 'tensorflow'` | Relancer : `pip install -r requirements.txt` |
| `FileNotFoundError: sp500_preprocessed.npz` | Lancer d'abord : `python main.py --step preprocessing` |
| Erreur CUDA | Normal, TensorFlow utilise le CPU. Si vous avez GPU : `pip install tensorflow-gpu` |
| Mémoire insuffisante | Réduire `batch_size` dans `src/model.py` (64 → 32) |

---

## 📚 Fichiers importants à connaître

| Fichier | Rôle |
|---------|------|
| `main.py` | Point d'entrée principal |
| `src/preprocessing.py` | Télécharge et prépare les données |
| `src/model.py` | Entraîne et évalue le modèle LSTM |
| `config.py` | Configuration du projet |
| `requirements.txt` | Liste des dépendances |

---

## 🎓 Prochaines étapes

1. ✅ Lancez le pipeline
2. 📊 Explorez les résultats dans `reports/`
3. 🔧 Modifiez les hyperparamètres pour améliorer le modèle
4. 📈 Backtestez avec vos propres critères

---

**Questions ?** Consultez le [README.md](README.md) complet pour plus de détails.
