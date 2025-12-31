#!/usr/bin/env python
# ============================================
# RiskVaR - Main Pipeline Runner
# ============================================

import sys
import os
from pathlib import Path
import argparse

# Add src directory to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

def run_preprocessing():
    """Run data preprocessing pipeline"""
    print("\n" + "="*60)
    print("ÉTAPE 1: PRÉTRAITEMENT DES DONNÉES")
    print("="*60)
    
    try:
        from src import preprocessing
        print("✅ Prétraitement terminé avec succès!")
        return True
    except Exception as e:
        print(f"❌ Erreur lors du prétraitement: {e}")
        return False

def run_model():
    """Run model training and evaluation"""
    print("\n" + "="*60)
    print("ÉTAPE 2: ENTRAÎNEMENT ET ÉVALUATION DU MODÈLE")
    print("="*60)
    
    # Check if preprocessed data exists
    data_path = PROJECT_ROOT / "data" / "sp500_preprocessed.npz"
    if not data_path.exists():
        print("❌ Erreur: Les données prétraitées n'existent pas!")
        print(f"   Chemin attendu: {data_path}")
        print("   Exécutez d'abord le prétraitement.")
        return False
    
    try:
        from src import model
        print("✅ Entraînement et évaluation terminés avec succès!")
        return True
    except Exception as e:
        print(f"❌ Erreur lors de l'entraînement: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="RiskVaR Pipeline Runner")
    parser.add_argument(
        "--step",
        choices=["preprocessing", "model", "all"],
        default="all",
        help="Quelle étape exécuter"
    )
    parser.add_argument(
        "--skip-preprocessing",
        action="store_true",
        help="Sauter le prétraitement et utiliser les données existantes"
    )
    
    args = parser.parse_args()
    
    print("\n" + "█"*60)
    print("  🎯 RiskVaR - Prédiction de Value-at-Risk (S&P 500)")
    print("█"*60)
    
    success = True
    
    if args.step in ["all", "preprocessing"]:
        if not args.skip_preprocessing:
            success = run_preprocessing()
            if not success:
                print("\n⚠️  Pipeline arrêté à cause d'une erreur.")
                sys.exit(1)
        else:
            print("\n⏭️  Prétraitement ignoré (--skip-preprocessing utilisé)")
    
    if success and args.step in ["all", "model"]:
        success = run_model()
        if not success:
            print("\n⚠️  Pipeline arrêté à cause d'une erreur.")
            sys.exit(1)
    
    if success:
        print("\n" + "█"*60)
        print("✅ PIPELINE TERMINÉ AVEC SUCCÈS!")
        print("█"*60)
        print("\n📊 Résultats disponibles dans:")
        print(f"   - {PROJECT_ROOT / 'reports'} (graphiques et CSV)")
        print(f"   - {PROJECT_ROOT / 'models'} (modèles)")
        print(f"   - {PROJECT_ROOT / 'artifacts'} (configuration, scaler)")

if __name__ == "__main__":
    main()
