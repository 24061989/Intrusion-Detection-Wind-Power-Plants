# Data Directory

This directory contains all datasets used in the intrusion detection research.

## Directory Structure

```
data/
├── raw/                    # Original data files
├── processed/              # Processed datasets
├── experiment_a/           # Experiment A (Zero-Shot) splits
└── experiment_b/           # Experiment B (Supervised) splits
```

## Raw Data

### labels_attack_v2.csv
**Description:** Authoritative attack window labels

**Columns:**
- `exp_id`: Experiment identifier
- `role`: Device role (hmi, gw, plc)
- `src_ip`: Attacker source IP address
- `attack_label`: Attack type (e.g., hmi_slow_drift, hmi_forced_curtailment)
- `start_epoch`: Attack start time (UNIX epoch seconds)
- `end_epoch`: Attack end time (UNIX epoch seconds)
- `start_iso`: Attack start time (ISO format, optional)
- `end_iso`: Attack end time (ISO format, optional)

**Statistics:**
- Total rows: 166 attack windows
- Attack types: 5 unique types
- Unique attacker IPs: 83

**Time range:** November 20, 2025 (12:37 PM - 5:58 PM)

### openfast_IEC61400_25_v2.csv
**Description:** Wind turbine operational telemetry from OpenFAST simulation

**Columns:**
- `time_s`: Simulation time in seconds (0-30s)
- `WROT_OoPDefl1_m`: Rotor out-of-plane deflection (meters)
- `WROT_IPDefl1_m`: Rotor in-plane deflection (meters)
- `WPIT1_Ang_deg`: Pitch angle (degrees)
- `WTUR_Azimuth_deg`: Turbine azimuth (degrees)
- `WROT_Speed_rpm`: Rotor speed (RPM) ⭐
- `WGEN_Speed_rpm`: Generator speed (RPM) ⭐
- `WTOW_TopDisp_FA_m`: Tower top fore-aft displacement (meters)
- `WTOW_TopDisp_SS_m`: Tower top side-side displacement (meters)
- `WROT_Blade1_RootMy`: Blade 1 root moment
- `WROT_Thrust`: Rotor thrust ⭐
- `WROT_Torque`: Rotor torque ⭐
- `WROT_P_kW`: Rotor power (kW) ⭐
- `WTOW_BaseFx_kN`: Tower base force X (kN)
- `WTOW_BaseFy_kN`: Tower base force Y (kN)
- `WTOW_BaseFz_kN`: Tower base force Z (kN)
- `WTOW_BaseMx_kNm`: Tower base moment X (kNm)
- `WTOW_BaseMy_kNm`: Tower base moment Y (kNm)
- `WTOW_BaseMz_kNm`: Tower base moment Z (kNm)

**Statistics:**
- Total samples: 601
- Sampling frequency: ~20 Hz
- Duration: 30 seconds (simulation)
- Standard: IEC 61400-25 compliant

**Note:** Telemetry is turbine-level, NOT IP-specific. Same values apply to all network flows.

## Processed Data

### step1_all_flows_unified.csv
**Description:** All network flows unified from attack and benign CSVs

**Statistics:**
- Total rows: 2,169 flows
- Attack flows: 309 (14.2%)
- Benign flows: 1,860 (85.8%)
- Columns: 90 (raw flow features + metadata)
- Time range: November 18-20, 2025 (38.1 hours)

**Key Columns:**
- `src_ip`, `dst_ip`: IP addresses
- `src_port`, `dst_port`: Port numbers
- `protocol`: Network protocol
- `timestamp`: Flow timestamp
- `flow_duration`: Duration in seconds
- `tot_fwd_pkts`, `tot_bwd_pkts`: Packet counts
- `flow_byts_s`, `flow_pkts_s`: Rates
- TCP flags, IAT statistics, packet sizes

### step2_flows_labeled_adjusted.csv
**Description:** Flows with attack/benign labels applied

**Statistics:**
- Same as step1 (2,169 rows)
- Additional columns:
  - `is_attack`: Binary label (0=benign, 1=attack)
  - `attack_type`: Attack type or "benign"
  - `source_label`: Original source (attack/benign folder)

**Note:** Time mismatch between flow timestamps and labels_attack_v2.csv led to using source folder labels.

### step3_flows_with_telemetry.csv
**Description:** Final merged dataset with telemetry features

**Statistics:**
- Total rows: 2,169 flows
- Total columns: 163 (90 network + 72 telemetry + metadata)
- Telemetry features: 72 (18 variables × 4 statistics: mean, std, min, max)

**Feature Categories:**
- Network flow features: ~90
- Telemetry features: 72 (WROT_*, WGEN_*, WTOW_*, WTUR_*, WPIT_*)
- Metadata: timestamps, IPs, labels

**Telemetry Merge Method:**
- Aggregate statistics (mean, std, min, max) computed globally
- Broadcast to ALL flows (turbine-level, not IP-specific)
- Result: Constant values across all flows → removed during cleaning

### feature_names.json
**Description:** List of 65 final feature names after cleaning

**Cleaning Applied:**
- Dropped 86 constant/zero columns
- Dropped timestamp columns (kept as metadata)
- Dropped high-cardinality IDs (IPs, MACs)
- Retained 65 discriminative features

## Experiment Splits

### Experiment A (Zero-Shot Anomaly Detection)

**Design:** All attacks reserved for testing (zero-shot learning)

**Statistics:**
- **Train:** 1,301 samples (0 attacks, 100% benign)
- **Validation:** 433 samples (0 attacks, 100% benign)
- **Test:** 435 samples (309 attacks [71%], 126 benign [29%])

**Files:**
- `X_train.csv`, `y_train.csv`, `meta_train.csv`
- `X_val.csv`, `y_val.csv`, `meta_val.csv`
- `X_test.csv`, `y_test.csv`, `meta_test.csv`

**Purpose:** Evaluate anomaly detection without labeled attacks in training.

### Experiment B (Supervised Learning)

**Design:** 60% attacks in train+val, 40% in test

**Statistics:**
- **Train:** 1,245 samples (129 attacks [10.4%], 1,116 benign [89.6%])
- **Validation:** 428 samples (56 attacks [13.1%], 372 benign [86.9%])
- **Test:** 496 samples (124 attacks [25.0%], 372 benign [75.0%])

**Files:**
- `X_train_expB.csv`, `y_train_expB.csv`
- `X_val_expB.csv`, `y_val_expB.csv`
- `X_test_expB.csv`, `y_test_expB.csv`

**Purpose:** Evaluate supervised learning with labeled attacks.

## Feature Descriptions

### Network Flow Features (65 total)

**Categories:**
1. **Flow Statistics** (10 features)
   - Duration, byte rates, packet rates
   - Forward/backward rates

2. **Packet Metrics** (20 features)
   - Total packets (forward/backward)
   - Packet lengths (mean, min, max, std)
   - Forward/backward packet lengths

3. **Inter-Arrival Time (IAT)** (15 features)
   - Mean, std, min, max for flow, forward, backward
   - IAT total, forward, backward

4. **TCP Flags** (8 features)
   - SYN, ACK, PSH, URG, FIN, RST counts

5. **Bidirectional Metrics** (12 features)
   - Subflow statistics
   - Active/idle times

### Telemetry Features (72 merged, 0 retained after cleaning)

**Original Variables (18):**
- Rotor: speed, torque, power, thrust, deflection
- Generator: speed
- Tower: displacement, forces, moments
- Turbine: azimuth
- Pitch: angle

**Statistics per Variable (4):**
- mean, std, min, max

**Total:** 18 variables × 4 statistics = 72 features

**Note:** All telemetry features removed during cleaning due to constant values (global aggregation).

## Attack Types

### Single Type Limitation
- **Primary:** IP sweep (308 of 309 attacks from sweep_attack_v2.csv)
- **Implication:** Limited generalization assessment

### Recommended Additional Types
1. DoS attacks (SYN flood, UDP flood)
2. Reconnaissance (port scans, network mapping)
3. Data exfiltration
4. Command injection
5. Man-in-the-middle

**Target:** 100+ samples per attack type

## Usage Examples

### Load Data

```python
import pandas as pd

# Load final merged dataset
data = pd.read_csv('data/processed/step3_flows_with_telemetry.csv')

# Load Experiment A splits
X_train = pd.read_csv('data/experiment_a/X_train.csv')
y_train = pd.read_csv('data/experiment_a/y_train.csv')['is_attack'].values

# Load Experiment B splits
X_train_b = pd.read_csv('data/experiment_b/X_train_expB.csv')
y_train_b = pd.read_csv('data/experiment_b/y_train_expB.csv')['is_attack'].values
```

### Inspect Data

```python
# Check shapes
print(f"X_train shape: {X_train.shape}")
print(f"y_train shape: {y_train.shape}")

# Check class distribution
import numpy as np
unique, counts = np.unique(y_train, return_counts=True)
print(f"Class distribution: {dict(zip(unique, counts))}")

# View sample
print(X_train.head())
```

## Data Quality Notes

**Strengths:**
- Real network traffic from wind farm testbed
- IEC 61400-25 compliant telemetry
- Pre-split data for reproducibility
- Clean, well-documented format

**Limitations:**
- Limited attack diversity (single type: IP sweep)
- Small sample size (309 attacks)
- Telemetry granularity (aggregate statistics)
- Time misalignment (flows vs labels)

**Recommendations for Future Work:**
- Collect 500+ diverse attacks
- Time-synchronized telemetry extraction
- Higher frequency sampling (1 Hz → 10 Hz)
- Multiple wind farm configurations

## Questions?

See main README.md or contact authors.
