#!/usr/bin/env python
# ============================================
# RiskVaR - Health Check & Diagnostic Script
# ============================================

import sys
import os
from pathlib import Path

def check_python_version():
    """Vérifier la version Python"""
    print("\n🐍 VÉRIFICATION PYTHON")
    print("-" * 50)
    version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    print(f"Version Python: {version}")
    
    if sys.version_info.major >= 3 and sys.version_info.minor >= 9:
        print("✅ Version Python OK (≥3.9)")
        return True
    else:
        print("❌ Version Python trop ancienne (< 3.9)")
        return False

def check_directories():
    """Vérifier la structure des répertoires"""
    print("\n📁 VÉRIFICATION STRUCTURE")
    print("-" * 50)
    
    base_dir = Path(__file__).parent
    required_dirs = {
        "src": "Code source",
        "data": "Données",
        "artifacts": "Artefacts",
        "models": "Modèles",
        "reports": "Résultats"
    }
    
    all_ok = True
    for dir_name, description in required_dirs.items():
        dir_path = base_dir / dir_name
        exists = "✅" if dir_path.exists() else "❌"
        print(f"{exists} {dir_name:15} ({description})")
        if not dir_path.exists():
            all_ok = False
    
    return all_ok

def check_files():
    """Vérifier les fichiers principaux"""
    print("\n📄 VÉRIFICATION FICHIERS")
    print("-" * 50)
    
    base_dir = Path(__file__).parent
    required_files = {
        "main.py": "Script principal",
        "config.py": "Configuration",
        "requirements.txt": "Dépendances",
        "README.md": "Documentation",
        "src/preprocessing.py": "Prétraitement",
        "src/model.py": "Modèle LSTM"
    }
    
    all_ok = True
    for file_name, description in required_files.items():
        file_path = base_dir / file_name
        exists = "✅" if file_path.exists() else "❌"
        print(f"{exists} {file_name:30} ({description})")
        if not file_path.exists():
            all_ok = False
    
    return all_ok

def check_packages():
    """Vérifier les packages Python importants"""
    print("\n📦 VÉRIFICATION PACKAGES")
    print("-" * 50)
    
    packages = {
        "numpy": "Calculs numériques",
        "pandas": "Manipulation données",
        "yfinance": "Données financières",
        "sklearn": "Machine Learning",
        "tensorflow": "Deep Learning",
        "matplotlib": "Visualisation"
    }
    
    all_ok = True
    for package_name, description in packages.items():
        try:
            __import__(package_name)
            print(f"✅ {package_name:20} ({description})")
        except ImportError:
            print(f"❌ {package_name:20} ({description}) - À installer")
            all_ok = False
    
    return all_ok

def check_internet():
    """Vérifier la connexion Internet"""
    print("\n🌐 VÉRIFICATION INTERNET")
    print("-" * 50)
    
    try:
        import socket
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        print("✅ Connexion Internet OK")
        return True
    except OSError:
        print("❌ Pas de connexion Internet détectée")
        return False

def main():
    print("\n" + "="*50)
    print("🎯 RiskVaR - Health Check & Diagnostic")
    print("="*50)
    
    results = {
        "Python": check_python_version(),
        "Répertoires": check_directories(),
        "Fichiers": check_files(),
        "Packages": check_packages(),
        "Internet": check_internet()
    }
    
    print("\n" + "="*50)
    print("📊 RÉSUMÉ")
    print("="*50)
    
    for check_name, result in results.items():
        status = "✅ OK" if result else "⚠️ À FAIRE"
        print(f"{check_name:20} {status}")
    
    all_ok = all(results.values())
    
    print("\n" + "="*50)
    if all_ok:
        print("✅ TOUS LES CHECKS SONT PASSÉS!")
        print("\nVous pouvez maintenant lancer:")
        print("  python main.py --step all")
    else:
        print("⚠️  CERTAINS CHECKS ONT ÉCHOUÉ")
        print("\nActions recommandées:")
        if not results["Packages"]:
            print("  1. Installer les dépendances:")
            print("     pip install -r requirements.txt")
        if not results["Internet"]:
            print("  2. Vérifier votre connexion Internet")
            print("     (nécessaire pour télécharger les données)")
    
    print("="*50 + "\n")
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
