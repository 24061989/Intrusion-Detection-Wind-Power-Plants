"""
Configuration file for the intrusion detection pipeline.
Contains all hyperparameters, file paths, and settings.
"""

import os

# ============================================================================
# PATHS
# ============================================================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')
MODELS_DIR = os.path.join(BASE_DIR, 'models')

# Raw data paths
RAW_DATA_DIR = os.path.join(DATA_DIR, 'raw')
LABELS_FILE = os.path.join(RAW_DATA_DIR, 'labels_attack_v2.csv')
TELEMETRY_FILE = os.path.join(RAW_DATA_DIR, 'openfast_IEC61400_25_v2.csv')

# Processed data paths
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, 'processed')
UNIFIED_FLOWS_FILE = os.path.join(PROCESSED_DATA_DIR, 'step1_all_flows_unified.csv')
LABELED_FLOWS_FILE = os.path.join(PROCESSED_DATA_DIR, 'step2_flows_labeled_adjusted.csv')
MERGED_DATA_FILE = os.path.join(PROCESSED_DATA_DIR, 'step3_flows_with_telemetry.csv')
FEATURE_NAMES_FILE = os.path.join(PROCESSED_DATA_DIR, 'feature_names.json')

# Experiment data directories
EXPERIMENT_A_DIR = os.path.join(DATA_DIR, 'experiment_a')
EXPERIMENT_B_DIR = os.path.join(DATA_DIR, 'experiment_b')

# ============================================================================
# DATA PROCESSING
# ============================================================================
# Feature cleaning
DROP_ZERO_COLUMNS = True
DROP_CONSTANT_COLUMNS = True
DROP_TIMESTAMP_COLUMNS = True
DROP_ID_COLUMNS = True  # src_ip, dst_ip, MACs

# Telemetry merge
TELEMETRY_TIME_COLUMN = 'time_s'
TELEMETRY_AGGREGATIONS = ['mean', 'std', 'min', 'max']  # Statistics to compute

# ============================================================================
# TRAIN/VAL/TEST SPLITS
# ============================================================================
# Experiment A (Zero-Shot)
EXPERIMENT_A_SPLIT_RATIOS = {
    'train': 0.60,
    'val': 0.20,
    'test': 0.20
}
EXPERIMENT_A_ZERO_SHOT = True  # All attacks in test set

# Experiment B (Supervised)
EXPERIMENT_B_SPLIT_RATIOS = {
    'train': 0.60,
    'val': 0.20,
    'test': 0.20
}
EXPERIMENT_B_ATTACK_TRAIN_RATIO = 0.60  # 60% of attacks in train+val, 40% in test

# ============================================================================
# MODEL HYPERPARAMETERS
# ============================================================================
# Random seed for reproducibility
RANDOM_SEED = 42

# XGBoost (Isolation Forest for Exp A, Supervised for Exp B)
XGBOOST_PARAMS_EXP_A = {
    'n_estimators': 100,
    'contamination': 0.15,
    'random_state': RANDOM_SEED,
    'n_jobs': -1
}

XGBOOST_PARAMS_EXP_B = {
    'n_estimators': 100,
    'max_depth': 3,
    'learning_rate': 0.05,
    'subsample': 0.8,
    'colsample_bytree': 1.0,
    'random_state': RANDOM_SEED,
    'use_label_encoder': False,
    'eval_metric': 'logloss'
}

# XGBoost Grid Search
XGBOOST_GRID_SEARCH_PARAMS = {
    'n_estimators': [100, 200, 300],
    'max_depth': [3, 5, 7],
    'learning_rate': [0.01, 0.05, 0.1],
    'subsample': [0.8, 1.0],
    'colsample_bytree': [0.8, 1.0]
}
XGBOOST_GRID_SEARCH_CV = 3
XGBOOST_GRID_SEARCH_SCORING = 'roc_auc'

# LSTM
LSTM_PARAMS = {
    'hidden_size': 64,
    'num_layers': 2,
    'dropout': 0.3,
    'learning_rate': 0.001,
    'epochs': 50,
    'batch_size': 32,
    'patience': 10  # Early stopping patience
}

# GNN Models (TGN, DySAT, DyGNN)
GNN_PARAMS = {
    'hidden_size': 64,
    'num_layers': 2,
    'dropout': 0.3,
    'learning_rate': 0.001,
    'epochs': 50,
    'batch_size': 32
}

# ============================================================================
# EVALUATION
# ============================================================================
EVALUATION_METRICS = [
    'accuracy',
    'precision',
    'recall',
    'f1',
    'auroc',
    'auprc'
]

# Threshold analysis
THRESHOLD_VALUES = [0.3, 0.5, 0.7]

# ============================================================================
# VISUALIZATION
# ============================================================================
FIGURE_DPI = 300
FIGURE_SIZE_ROC = (10, 8)
FIGURE_SIZE_PR = (10, 8)
FIGURE_SIZE_CM = (6, 5)
FIGURE_FORMAT = 'png'

# ============================================================================
# LOGGING
# ============================================================================
LOG_LEVEL = 'INFO'
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
