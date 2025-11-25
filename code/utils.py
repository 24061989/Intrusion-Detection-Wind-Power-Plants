"""
Utility functions for the intrusion detection pipeline.
"""

import pandas as pd
import numpy as np
import json
import os
import logging
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, confusion_matrix,
    roc_curve, precision_recall_curve
)
import matplotlib.pyplot as plt
import seaborn as sns

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def set_random_seed(seed=42):
    """Set random seed for reproducibility."""
    import random
    import torch
    
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    
    logger.info(f"Random seed set to {seed}")


def load_json(filepath):
    """Load JSON file."""
    with open(filepath, 'r') as f:
        return json.load(f)


def save_json(data, filepath):
    """Save data to JSON file."""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    logger.info(f"Saved JSON to {filepath}")


def compute_metrics(y_true, y_pred, y_pred_proba=None):
    """
    Compute all evaluation metrics.
    
    Args:
        y_true: True labels
        y_pred: Predicted labels
        y_pred_proba: Predicted probabilities (optional)
    
    Returns:
        dict: Dictionary of metrics
    """
    metrics = {
        'accuracy': accuracy_score(y_true, y_pred),
        'precision': precision_score(y_true, y_pred, zero_division=0),
        'recall': recall_score(y_true, y_pred, zero_division=0),
        'f1': f1_score(y_true, y_pred, zero_division=0),
    }
    
    # Add AUROC and AUPRC if probabilities provided
    if y_pred_proba is not None and len(np.unique(y_true)) > 1:
        try:
            metrics['auroc'] = roc_auc_score(y_true, y_pred_proba)
            metrics['auprc'] = average_precision_score(y_true, y_pred_proba)
        except Exception as e:
            logger.warning(f"Could not compute AUROC/AUPRC: {e}")
            metrics['auroc'] = 0.0
            metrics['auprc'] = 0.0
    else:
        metrics['auroc'] = 0.0
        metrics['auprc'] = 0.0
    
    return metrics


def plot_roc_curve(y_true, y_pred_proba, model_name='Model', save_path=None, dpi=300):
    """
    Plot ROC curve.
    
    Args:
        y_true: True labels
        y_pred_proba: Predicted probabilities
        model_name: Name of the model
        save_path: Path to save figure (optional)
        dpi: Figure DPI
    """
    fpr, tpr, _ = roc_curve(y_true, y_pred_proba)
    auroc = roc_auc_score(y_true, y_pred_proba)
    
    plt.figure(figsize=(10, 8))
    plt.plot(fpr, tpr, label=f'{model_name} (AUROC={auroc:.3f})', linewidth=2)
    plt.plot([0, 1], [0, 1], 'k--', label='Random', linewidth=1)
    plt.xlabel('False Positive Rate', fontsize=12)
    plt.ylabel('True Positive Rate', fontsize=12)
    plt.title('ROC Curve', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=dpi, bbox_inches='tight')
        logger.info(f"ROC curve saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_pr_curve(y_true, y_pred_proba, model_name='Model', save_path=None, dpi=300):
    """
    Plot Precision-Recall curve.
    
    Args:
        y_true: True labels
        y_pred_proba: Predicted probabilities
        model_name: Name of the model
        save_path: Path to save figure (optional)
        dpi: Figure DPI
    """
    precision, recall, _ = precision_recall_curve(y_true, y_pred_proba)
    auprc = average_precision_score(y_true, y_pred_proba)
    
    plt.figure(figsize=(10, 8))
    plt.plot(recall, precision, label=f'{model_name} (AUPRC={auprc:.3f})', linewidth=2)
    plt.xlabel('Recall', fontsize=12)
    plt.ylabel('Precision', fontsize=12)
    plt.title('Precision-Recall Curve', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=dpi, bbox_inches='tight')
        logger.info(f"PR curve saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_confusion_matrix(y_true, y_pred, model_name='Model', save_path=None, dpi=300):
    """
    Plot confusion matrix.
    
    Args:
        y_true: True labels
        y_pred: Predicted labels
        model_name: Name of the model
        save_path: Path to save figure (optional)
        dpi: Figure DPI
    """
    cm = confusion_matrix(y_true, y_pred)
    
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['Benign', 'Attack'], yticklabels=['Benign', 'Attack'])
    plt.title(f'Confusion Matrix - {model_name}', fontsize=14, fontweight='bold')
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=dpi, bbox_inches='tight')
        logger.info(f"Confusion matrix saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def print_metrics_summary(metrics, prefix=''):
    """Print formatted metrics summary."""
    logger.info(f"{prefix}Metrics Summary:")
    logger.info(f"  Accuracy:  {metrics['accuracy']:.3f}")
    logger.info(f"  Precision: {metrics['precision']:.3f}")
    logger.info(f"  Recall:    {metrics['recall']:.3f}")
    logger.info(f"  F1:        {metrics['f1']:.3f}")
    logger.info(f"  AUROC:     {metrics['auroc']:.3f}")
    logger.info(f"  AUPRC:     {metrics['auprc']:.3f}")


def create_results_dataframe(results_dict):
    """
    Create pandas DataFrame from results dictionary.
    
    Args:
        results_dict: Dictionary with model names as keys and metrics as values
    
    Returns:
        pd.DataFrame: Results dataframe
    """
    rows = []
    for model_name, metrics in results_dict.items():
        row = {'Model': model_name}
        row.update(metrics)
        rows.append(row)
    
    return pd.DataFrame(rows)


def normalize_time_column(df, timestamp_col='timestamp'):
    """
    Normalize timestamp column to epoch seconds.
    
    Args:
        df: DataFrame with timestamp column
        timestamp_col: Name of timestamp column
    
    Returns:
        pd.DataFrame: DataFrame with normalized time columns
    """
    if timestamp_col in df.columns:
        try:
            if pd.api.types.is_numeric_dtype(df[timestamp_col]):
                df['flow_start_time'] = df[timestamp_col]
                df['flow_end_time'] = df[timestamp_col]
            else:
                df['timestamp_dt'] = pd.to_datetime(df[timestamp_col])
                df['flow_start_time'] = df['timestamp_dt'].astype('int64') / 1e9
                df['flow_end_time'] = df['flow_start_time']
        except Exception as e:
            logger.warning(f"Could not normalize timestamp: {e}")
            df['flow_start_time'] = 0
            df['flow_end_time'] = 0
    else:
        logger.warning(f"Timestamp column '{timestamp_col}' not found")
        df['flow_start_time'] = 0
        df['flow_end_time'] = 0
    
    return df


def check_class_imbalance(y, verbose=True):
    """
    Check class imbalance in labels.
    
    Args:
        y: Labels array
        verbose: Whether to print summary
    
    Returns:
        dict: Class distribution statistics
    """
    unique, counts = np.unique(y, return_counts=True)
    distribution = dict(zip(unique, counts))
    
    if verbose:
        logger.info("Class Distribution:")
        for label, count in distribution.items():
            logger.info(f"  Class {label}: {count} ({count/len(y)*100:.1f}%)")
    
    # Compute imbalance ratio
    if len(unique) == 2:
        ratio = max(counts) / min(counts)
        if verbose:
            logger.info(f"  Imbalance Ratio: {ratio:.2f}:1")
        distribution['imbalance_ratio'] = ratio
    
    return distribution


def ensure_dir(directory):
    """Ensure directory exists, create if not."""
    os.makedirs(directory, exist_ok=True)
    return directory
