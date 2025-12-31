# 📚 INDEX DE LA DOCUMENTATION

Bienvenue dans **RiskVaR** ! Voici tous les fichiers de documentation disponibles.

---

## 🎯 PAR OÙ COMMENCER ?

### 🟢 **Je suis pressé (5 minutes)**
→ Lire : [QUICKSTART.md](QUICKSTART.md)

### 🟡 **Je veux comprendre le projet (15 minutes)**
→ Lire : [README.md](README.md)

### 🔵 **Je veux installer localement (30 minutes)**
→ Lire : [INSTALLATION.md](INSTALLATION.md)

### 🟣 **Je veux modifier les paramètres (1 heure)**
→ Lire : [ADVANCED_CONFIG.md](ADVANCED_CONFIG.md)

### ⚫ **Je veux comprendre la structure (20 minutes)**
→ Lire : [STRUCTURE.md](STRUCTURE.md)

---

## 📄 LISTE DE TOUS LES FICHIERS

### 📖 Documentation (à lire)

| Fichier | Durée | Objectif |
|---------|-------|----------|
| **[QUICKSTART.md](QUICKSTART.md)** | ⏱️ 5 min | Lancer le projet en 5 minutes |
| **[README.md](README.md)** | ⏱️ 15 min | Documentation complète |
| **[INSTALLATION.md](INSTALLATION.md)** | ⏱️ 30 min | Guide d'installation Windows |
| **[STRUCTURE.md](STRUCTURE.md)** | ⏱️ 20 min | Structure & pipeline du projet |
| **[ADVANCED_CONFIG.md](ADVANCED_CONFIG.md)** | ⏱️ 45 min | Configuration avancée & tuning |
| **[INDEX.md](INDEX.md)** | ⏱️ 5 min | Ce fichier |

### 🐍 Code source

| Fichier | Rôle | Lignes |
|---------|------|--------|
| **[main.py](main.py)** | 🚀 Orchestre l'exécution | ~70 |
| **[config.py](config.py)** | ⚙️ Configuration générale | ~25 |
| **[src/preprocessing.py](src/preprocessing.py)** | 🔧 Prétraitement données | ~250 |
| **[src/model.py](src/model.py)** | 🧠 Modèle LSTM | ~300 |
| **[src/__init__.py](src/__init__.py)** | 📦 Package Python | ~3 |

### 📦 Configuration

| Fichier | Description |
|---------|-------------|
| **[requirements.txt](requirements.txt)** | Dépendances Python |
| **[.gitignore](.gitignore)** | Fichiers ignorés par Git |

### 📁 Répertoires (auto-générés)

| Dossier | Contenu | Note |
|---------|---------|------|
| **data/** | Données prétraitées | Créé par preprocessing.py |
| **artifacts/** | Config JSON + scaler | Créé par preprocessing.py |
| **models/** | Modèles entraînés | Créé par model.py |
| **reports/** | Résultats & graphiques | Créé par model.py |

---

## 🔄 WORKFLOW RECOMMANDÉ

```
1️⃣ INSTALLATION & SETUP
   └─ Lire: INSTALLATION.md
   └─ Exécuter: pip install -r requirements.txt

2️⃣ PREMIÈRE EXÉCUTION
   └─ Lire: QUICKSTART.md
   └─ Exécuter: python main.py --step all

3️⃣ ANALYSE DES RÉSULTATS
   └─ Consulter: reports/*.png, reports/*.csv

4️⃣ OPTIMISATION (optionnel)
   └─ Lire: ADVANCED_CONFIG.md
   └─ Modifier: src/preprocessing.py, src/model.py
   └─ Réexécuter: python main.py --step all

5️⃣ COMPRÉHENSION APPROFONDIE
   └─ Lire: STRUCTURE.md
   └─ Analyser: src/*.py
```

---

## ❓ FAQ RAPIDE

### Q: Par où je commence ?
**R:** Lire [QUICKSTART.md](QUICKSTART.md), puis exécuter `python main.py --step all`

### Q: Où sont les résultats ?
**R:** Dans le dossier `reports/` après l'exécution

### Q: Comment changer les paramètres ?
**R:** Voir [ADVANCED_CONFIG.md](ADVANCED_CONFIG.md)

### Q: Le modèle est entraîné ?
**R:** Vous devez l'entraîner vous-même avec `python main.py`

### Q: Quel est le coût computationnel ?
**R:** 30-60 min CPU, 10-30 min GPU

### Q: Puis-je utiliser mes propres données ?
**R:** Oui, modifier `TICKER` et dates dans [src/preprocessing.py](src/preprocessing.py)

### Q: Comment interpréter les résultats ?
**R:** Voir section "Résultats" dans [README.md](README.md#résultats-et-sorties)

---

## 🎯 OBJECTIFS PAR CAS D'USAGE

### 👤 Je suis **Data Scientist** 
→ Lire : README.md + ADVANCED_CONFIG.md
→ Modifier : src/preprocessing.py, src/model.py
→ Optimiser : hyperparamètres, architecture

### 👤 Je suis **Développeur**
→ Lire : STRUCTURE.md + README.md
→ Analyser : main.py, config.py
→ Étendre : ajouter nouvelles features, nouveaux modèles

### 👤 Je suis **Analyste financier**
→ Lire : README.md + QUICKSTART.md
→ Interpréter : reports/*.json, reports/*.png
→ Rapport : Utiliser les métriques VaR & Kupiec

### 👤 Je suis **Étudiant**
→ Lire : README.md + STRUCTURE.md
→ Comprendre : concepts VaR, LSTM, Quantile Regression
→ Expérimenter : ADVANCED_CONFIG.md

---

## 🔗 RESSOURCES EXTERNES

### Documentation Officielle
- [Python](https://docs.python.org/3/)
- [TensorFlow/Keras](https://tensorflow.org)
- [Pandas](https://pandas.pydata.org/docs/)
- [Scikit-learn](https://scikit-learn.org/stable/)

### Articles Académiques
- Koenker & Bassett (1978) - Quantile Regression
- Hochreiter & Schmidhuber (1997) - LSTM
- Kupiec (1995) - VaR Backtesting
- McNeil et al. (2015) - Quantitative Risk Management

### Tutoriels
- LSTM pour séries temporelles : https://www.tensorflow.org/guide/rnn
- Quantile Regression : https://en.wikipedia.org/wiki/Quantile_regression
- Value-at-Risk : https://en.wikipedia.org/wiki/Value_at_risk

---

## ⚡ COMMANDES PRINCIPALES

```bash
# Installation
pip install -r requirements.txt

# Lancer tout
python main.py --step all

# Prétraitement seulement
python main.py --step preprocessing

# Modèle seulement
python main.py --step model --skip-preprocessing

# Consulter structure
dir /s

# Éditer le code
code .
```

---

## 📞 SUPPORT

Si vous rencontrez un problème :

1. **Consultez d'abord** : [README.md](README.md#dépannage)
2. **Vérifiez** : requirements.txt et environnement Python
3. **Relancez** : `python main.py --step all`

---

## 📊 STATISTIQUES DU PROJET

| Metrique | Valeur |
|----------|--------|
| Total lignes code | ~650 |
| Nombre de fichiers | 14 |
| Documentation | 7 fichiers |
| Dépendances | ~15 packages |
| Temps d'entraînement | 30-60 min (CPU) |

---

## 🎉 VOUS ÊTES PRÊT !

Commencez maintenant : [QUICKSTART.md](QUICKSTART.md) ⚡

---

**Dernière mise à jour** : 30 décembre 2025  
**Version** : 1.0.0  
**Auteur** : RiskVaR Team
