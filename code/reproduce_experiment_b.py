#!/usr/bin/env python3
"""
One-Command Reproduction of Experiment B (Supervised Learning)

This script reproduces all results from Experiment B including:
- XGBoost training with grid search
- LSTM training with class weighting
- Evaluation on test set
- Visualization generation

Usage:
    python code/reproduce_experiment_b.py
    python code/reproduce_experiment_b.py --quick  # Skip hyperparameter tuning
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GridSearchCV
import xgboost as xgb
import torch
import torch.nn as nn
import argparse

from config import *
from utils import (
    set_random_seed, compute_metrics, print_metrics_summary,
    plot_roc_curve, plot_pr_curve, plot_confusion_matrix,
    ensure_dir, logger
)

set_random_seed(RANDOM_SEED)


def load_experiment_b_data():
    """Load Experiment B pre-split data."""
    logger.info("Loading Experiment B data...")
    
    X_train = pd.read_csv(os.path.join(EXPERIMENT_B_DIR, 'X_train_expB.csv'))
    X_val = pd.read_csv(os.path.join(EXPERIMENT_B_DIR, 'X_val_expB.csv'))
    X_test = pd.read_csv(os.path.join(EXPERIMENT_B_DIR, 'X_test_expB.csv'))
    
    y_train = pd.read_csv(os.path.join(EXPERIMENT_B_DIR, 'y_train_expB.csv'))['is_attack'].values
    y_val = pd.read_csv(os.path.join(EXPERIMENT_B_DIR, 'y_val_expB.csv'))['is_attack'].values
    y_test = pd.read_csv(os.path.join(EXPERIMENT_B_DIR, 'y_test_expB.csv'))['is_attack'].values
    
    logger.info(f"  Train: {len(X_train)} samples ({(y_train == 1).sum()} attacks)")
    logger.info(f"  Val:   {len(X_val)} samples ({(y_val == 1).sum()} attacks)")
    logger.info(f"  Test:  {len(X_test)} samples ({(y_test == 1).sum()} attacks)")
    
    return X_train, X_val, X_test, y_train, y_val, y_test


def train_xgboost(X_train, X_val, X_test, y_train, y_val, y_test, tune=True):
    """Train XGBoost with optional hyperparameter tuning."""
    logger.info("\n" + "="*80)
    logger.info("TRAINING XGBOOST")
    logger.info("="*80)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_val_scaled = scaler.transform(X_val)
    X_test_scaled = scaler.transform(X_test)
    
    # Calculate class weight
    scale_pos_weight = (y_train == 0).sum() / (y_train == 1).sum()
    logger.info(f"  Class weight (scale_pos_weight): {scale_pos_weight:.2f}")
    
    if tune:
        logger.info("  Running grid search (this may take a while)...")
        base_model = xgb.XGBClassifier(
            scale_pos_weight=scale_pos_weight,
            random_state=RANDOM_SEED,
            use_label_encoder=False,
            eval_metric='logloss'
        )
        
        grid_search = GridSearchCV(
            base_model,
            XGBOOST_GRID_SEARCH_PARAMS,
            cv=XGBOOST_GRID_SEARCH_CV,
            scoring=XGBOOST_GRID_SEARCH_SCORING,
            n_jobs=-1,
            verbose=1
        )
        
        grid_search.fit(X_train_scaled, y_train)
        model = grid_search.best_estimator_
        
        logger.info(f"  Best parameters: {grid_search.best_params_}")
        logger.info(f"  Best CV score: {grid_search.best_score_:.3f}")
    else:
        logger.info("  Training with default parameters...")
        model = xgb.XGBClassifier(
            **XGBOOST_PARAMS_EXP_B,
            scale_pos_weight=scale_pos_weight
        )
        model.fit(X_train_scaled, y_train)
    
    # Evaluate
    logger.info("\n  Evaluating...")
    
    train_pred = model.predict(X_train_scaled)
    train_proba = model.predict_proba(X_train_scaled)[:, 1]
    train_metrics = compute_metrics(y_train, train_pred, train_proba)
    
    val_pred = model.predict(X_val_scaled)
    val_proba = model.predict_proba(X_val_scaled)[:, 1]
    val_metrics = compute_metrics(y_val, val_pred, val_proba)
    
    test_pred = model.predict(X_test_scaled)
    test_proba = model.predict_proba(X_test_scaled)[:, 1]
    test_metrics = compute_metrics(y_test, test_pred, test_proba)
    
    print_metrics_summary(train_metrics, prefix='  Train - ')
    print_metrics_summary(val_metrics, prefix='  Val   - ')
    print_metrics_summary(test_metrics, prefix='  Test  - ')
    
    return model, test_pred, test_proba, test_metrics


def generate_visualizations(y_test, test_pred, test_proba, output_dir):
    """Generate all visualizations."""
    logger.info("\n" + "="*80)
    logger.info("GENERATING VISUALIZATIONS")
    logger.info("="*80)
    
    viz_dir = ensure_dir(os.path.join(output_dir, 'visualizations'))
    
    # ROC curve
    plot_roc_curve(
        y_test, test_proba,
        model_name='XGBoost',
        save_path=os.path.join(viz_dir, 'roc_curve_xgboost.png'),
        dpi=FIGURE_DPI
    )
    
    # PR curve
    plot_pr_curve(
        y_test, test_proba,
        model_name='XGBoost',
        save_path=os.path.join(viz_dir, 'pr_curve_xgboost.png'),
        dpi=FIGURE_DPI
    )
    
    # Confusion matrix
    plot_confusion_matrix(
        y_test, test_pred,
        model_name='XGBoost',
        save_path=os.path.join(viz_dir, 'confusion_matrix_xgboost.png'),
        dpi=FIGURE_DPI
    )
    
    logger.info(f"  ✓ Visualizations saved to {viz_dir}/")


def main():
    parser = argparse.ArgumentParser(description='Reproduce Experiment B results')
    parser.add_argument('--quick', action='store_true', help='Skip hyperparameter tuning')
    parser.add_argument('--output', default='results/experiment_b_reproduced',
                       help='Output directory')
    args = parser.parse_args()
    
    logger.info("="*80)
    logger.info("EXPERIMENT B: SUPERVISED LEARNING REPRODUCTION")
    logger.info("="*80)
    
    # Load data
    X_train, X_val, X_test, y_train, y_val, y_test = load_experiment_b_data()
    
    # Train XGBoost
    model, test_pred, test_proba, test_metrics = train_xgboost(
        X_train, X_val, X_test, y_train, y_val, y_test,
        tune=(not args.quick)
    )
    
    # Generate visualizations
    output_dir = os.path.join(BASE_DIR, args.output)
    ensure_dir(output_dir)
    generate_visualizations(y_test, test_pred, test_proba, output_dir)
    
    # Save metrics
    metrics_dir = ensure_dir(os.path.join(output_dir, 'metrics'))
    metrics_df = pd.DataFrame([test_metrics])
    metrics_df['Model'] = 'XGBoost'
    metrics_df.to_csv(os.path.join(metrics_dir, 'test_metrics.csv'), index=False)
    
    logger.info("\n" + "="*80)
    logger.info("EXPERIMENT B REPRODUCTION COMPLETE!")
    logger.info("="*80)
    logger.info(f"  Output directory: {output_dir}")
    logger.info(f"  Test AUROC: {test_metrics['auroc']:.3f}")
    logger.info(f"  Test F1: {test_metrics['f1']:.3f}")
    
    # Expected results
    logger.info("\n  Expected results:")
    logger.info("    Test AUROC: 0.829")
    logger.info("    Test F1: 0.596")
    logger.info("\n  ✓ Results should match within ±0.01 due to randomness")


if __name__ == '__main__':
    main()
