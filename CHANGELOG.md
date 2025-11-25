# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-25

### Added
- Initial release of reproducibility package
- Complete implementation of Experiment A (Zero-Shot Anomaly Detection)
- Complete implementation of Experiment B (Supervised Learning)
- Comprehensive data preprocessing pipeline
- Support for 5 models: XGBoost, LSTM, TGN, DySAT, DyGNN
- Telemetry integration methodology
- Ablation studies implementation
- Threshold analysis for operating point selection
- Publication-quality visualizations (300 DPI)
- Comprehensive documentation including:
  - 817-line README.md with detailed usage instructions
  - Journal-ready research report (15,000+ words)
  - 6 tables with LaTeX templates
  - Complete data dictionary
- Jupyter notebooks for interactive reproduction
- Configuration file for all hyperparameters
- Utility functions for evaluation and visualization
- Requirements.txt with all dependencies

### Datasets Included
- 2,169 network flows (309 attack, 1,860 benign)
- Pre-split data for Experiment A (Zero-Shot)
- Pre-split data for Experiment B (Supervised)
- Attack labels (166 attack windows)
- Turbine telemetry (601 samples, 18 IEC 61400-25 variables)

### Results Included
- All metrics tables (CSV format)
- All visualizations (PNG, 300 DPI)
- Model comparison results
- Ablation study results
- Threshold analysis

### Known Limitations
- Only 129 training attacks for Experiment B (limited by available data)
- Attack homogeneity: 308/309 from single source (IP sweep)
- Telemetry features removed during cleaning (constant values)
- Severe overfitting in Experiment B neural models

### Future Work
- Add support for new attack types
- Implement time-synchronized telemetry extraction
- Add data augmentation techniques (SMOTE, ADASYN)
- Implement few-shot learning approaches
- Add Docker containerization
- Add automated testing suite

## [Unreleased]

### Planned
- Dockerization for full environment reproducibility
- CI/CD pipeline for automated testing
- Additional attack type datasets
- Transfer learning examples
- Real-time detection deployment scripts
- Grafana dashboards for monitoring
