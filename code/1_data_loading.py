"""
Step 1: Data Loading and Unification
Load all flow CSVs and unify into single dataset.
"""

import pandas as pd
import numpy as np
import glob
import os
import sys
sys.path.append(os.path.dirname(__file__))

from config import *
from utils import logger, normalize_time_column, set_random_seed

set_random_seed(RANDOM_SEED)


def load_all_csvs(directory, label):
    """Load all CSVs from directory and concatenate."""
    logger.info(f"Loading {label} CSVs from {directory}...")
    
    csv_files = glob.glob(os.path.join(directory, '*.csv'))
    logger.info(f"  Found {len(csv_files)} CSV files")
    
    if not csv_files:
        logger.warning(f"No CSV files found in {directory}")
        return pd.DataFrame()
    
    dfs = []
    total_rows = 0
    
    for csv_file in sorted(csv_files):
        logger.info(f"  Reading {os.path.basename(csv_file)}...")
        df = pd.read_csv(csv_file)
        logger.info(f"    {len(df)} rows")
        dfs.append(df)
        total_rows += len(df)
    
    if dfs:
        combined = pd.concat(dfs, ignore_index=True)
        logger.info(f"  ✓ Combined: {len(combined)} total rows (verified: {total_rows} rows)")
        return combined
    else:
        logger.warning(f"  ⚠️  No CSV files found!")
        return pd.DataFrame()


def main():
    logger.info("="*80)
    logger.info("STEP 1: DATA LOADING AND UNIFICATION")
    logger.info("="*80)
    
    # Note: This script expects pre-extracted flow CSVs
    # For the reproducibility package, we use the already processed data
    
    # Load processed unified data
    if os.path.exists(UNIFIED_FLOWS_FILE):
        logger.info(f"Loading pre-processed unified flows from {UNIFIED_FLOWS_FILE}")
        df_unified = pd.read_csv(UNIFIED_FLOWS_FILE)
        logger.info(f"  Loaded {len(df_unified)} flows")
        logger.info(f"  Columns: {len(df_unified.columns)}")
        logger.info(f"  Attack flows: {(df_unified['is_attack'] == 1).sum()}")
        logger.info(f"  Benign flows: {(df_unified['is_attack'] == 0).sum()}")
        
        return df_unified
    else:
        logger.error(f"Unified flows file not found: {UNIFIED_FLOWS_FILE}")
        logger.info("Please ensure data is in the correct location.")
        return None


if __name__ == '__main__':
    df = main()
    if df is not None:
        logger.info("\n✓ Data loading complete!")
        logger.info(f"  Total flows: {len(df)}")
        logger.info(f"  Features: {len(df.columns)}")
