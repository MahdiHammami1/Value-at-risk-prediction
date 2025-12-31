# 💻 GUIDE D'INSTALLATION COMPLET (Windows)

## 📋 Prérequis

✅ **Windows 10/11**
✅ **Python 3.9+** (3.10 ou 3.11 recommandé)
✅ **Connexion Internet** (pour télécharger données & dépendances)
✅ **4GB RAM minimum** (8GB recommandé)

---

## 🚀 INSTALLATION ÉTAPE PAR ÉTAPE

### ✅ ÉTAPE 1 : Vérifier Python

Ouvrir une fenêtre terminal (cmd ou PowerShell) et vérifier :

```bash
python --version
```

**Résultat attendu** :
```
Python 3.10.x ou 3.11.x
```

**Si "commande non trouvée"** :
→ Installer Python depuis https://www.python.org/downloads/

---

### ✅ ÉTAPE 2 : Naviguer vers le dossier RiskVar

```bash
cd c:\Users\mahdi\Desktop\RiskVar
```

Vérifier qu'on est au bon endroit :
```bash
dir
```

Vous devriez voir :
```
README.md  requirements.txt  main.py  src/  data/  ...
```

---

### ✅ ÉTAPE 3 : Créer un environnement virtuel

**OPTION A : Avec venv (recommandé)**

```bash
python -m venv venv
```

Attendre quelques secondes...

**Activation** :
```bash
venv\Scripts\activate
```

Vous devriez voir `(venv)` au début du terminal.

**OPTION B : Avec Anaconda** (si vous avez conda)

```bash
conda create -n riskvar python=3.10
conda activate riskvar
```

---

### ✅ ÉTAPE 4 : Installer les dépendances

```bash
pip install -r requirements.txt
```

**Durée** : 5-15 minutes selon votre connexion

**Vous verrez** :
```
Collecting numpy>=1.24.0
Collecting pandas>=2.0.0
Collecting tensorflow>=2.13.0
...
Successfully installed ... (liste des packages)
```

---

### ✅ ÉTAPE 5 : Vérifier l'installation

```bash
python -c "import tensorflow; print(tensorflow.__version__)"
```

**Résultat attendu** :
```
2.13.0  (ou version plus récente)
```

```bash
python -c "import torch; print(torch.__version__)"
```

Si "ModuleNotFoundError" → Normal, PyTorch n'est pas nécessaire

---

## 🎯 PREMIÈRE EXÉCUTION

### Lancer le pipeline complet

```bash
python main.py --step all
```

**Cela va** :
1. Télécharger les données S&P 500
2. Prétraiter les données
3. Entraîner le modèle LSTM
4. Générer les rapports

**Durée estimée** : 30-60 minutes (CPU) ou 10-30 minutes (GPU)

**Progression attendue** :
```
✅ Data loaded: Train=..., Val=..., Test=...
📥 Downloading S&P 500 data...
✅ Downloaded 3750 days of data
🔧 Engineering features...
✅ Sequences created: X_train: (3600, 30, 11) ...
...
🚀 Training Quantile LSTM (VaR 95%)...
Epoch 1/100
64/64 [==============================] 15s 239ms/step
...
✅ PIPELINE TERMINÉ AVEC SUCCÈS!
```

---

## 📊 RÉSULTATS

Après exécution, consultez :

### 📄 Fichiers CSV
```
reports/preds_var95_quantile.csv
```
Ouvrir avec Excel/Notepad pour voir les prédictions

### 📊 Graphiques
```
reports/var95_backtest.png       ← Graphique principal
reports/violations.png           ← Violations VaR
reports/training_loss.png        ← Courbes d'apprentissage
```

### 📈 Métriques
```
reports/metrics_var95_quantile.json
```
Ouvrir avec Notepad ou VS Code pour vérifier les métriques

---

## 🔧 DÉPANNAGE DE L'INSTALLATION

### Erreur : "Python not found"
```
Solution: Installer Python depuis https://www.python.org
Cocher "Add Python to PATH" lors de l'installation
```

### Erreur : "venv not found" (création environnement)
```
Solution: Réessayer avec
py -m venv venv
# au lieu de
python -m venv venv
```

### Erreur : "pip is not recognized"
```
Solution: Activer l'environnement
venv\Scripts\activate
# Puis réessayer
pip install -r requirements.txt
```

### Erreur : "No module named 'tensorflow'" (après installation)
```
Solution 1: Vérifier que l'environnement est activé
venv\Scripts\activate

Solution 2: Réinstaller TensorFlow
pip install --upgrade tensorflow

Solution 3: Utiliser Python 3.10/3.11 (3.12+ non supporté)
```

### Erreur : "ModuleNotFoundError" lors du lancement
```
Solution: Vérifier que requirements.txt est à jour
pip install -r requirements.txt --upgrade --force-reinstall
```

---

## 💾 GESTION DE L'ESPACE DISQUE

**Espace requis** :
- Code : 100 MB
- Données téléchargées : 50 MB
- Modèle entraîné : 10 MB
- Résultats & graphiques : 50 MB

**Total** : ~250 MB

---

## 🚀 COMMANDES UTILES

### Activer l'environnement
```bash
venv\Scripts\activate
```

### Désactiver l'environnement
```bash
deactivate
```

### Lancer le pipeline
```bash
python main.py --step all
```

### Lancer seulement le prétraitement
```bash
python main.py --step preprocessing
```

### Lancer seulement l'entraînement
```bash
python main.py --step model --skip-preprocessing
```

### Lister les packages installés
```bash
pip list
```

### Mettre à jour pip
```bash
python -m pip install --upgrade pip
```

---

## 📱 ÉDITION DU CODE

### Ouvrir avec VS Code
```bash
code .
```

### Éditer paramètres
- `src/preprocessing.py` → Configuration données
- `src/model.py` → Configuration modèle
- `config.py` → Configuration générale

---

## 🎓 PROCHAINES ÉTAPES

1. ✅ Installation complète
2. ✅ Première exécution du pipeline
3. 📊 Analyser les résultats
4. 🔧 Modifier les paramètres si nécessaire
5. 🚀 Réentraîner le modèle

---

## 📞 AIDE

| Ressource | Lien |
|-----------|------|
| Python | https://www.python.org |
| TensorFlow | https://tensorflow.org |
| Pandas | https://pandas.pydata.org |
| VS Code | https://code.visualstudio.com |

---

**Installation prête !** 🎉

Procédez à l'exécution : `python main.py --step all`
