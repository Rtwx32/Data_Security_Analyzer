# Data Security Analyzer

A data-science project for **network intrusion detection**, plus a small set of
supporting security utilities. Built while studying for AWS certification to
apply data analysis and machine learning to real security data.

The centerpiece is a Jupyter notebook that trains and evaluates intrusion-detection
models on the **NSL-KDD** dataset, the standard benchmark for this task.

## Highlights

- Loads and labels the full NSL-KDD dataset (~126k training / ~22k test records).
- Exploratory analysis of class balance, traffic volume, and feature correlation.
- One-hot encoding, train/test column alignment, and feature scaling.
- **Random Forest** classifier evaluated on a held-out test set
  (~0.77 accuracy, ~0.97 precision) with confusion matrix and feature importances.
- **Isolation Forest** for unsupervised anomaly detection, trained on normal
  traffic only.
- Honest discussion of why test accuracy drops: NSL-KDD's deliberate train/test
  distribution shift.

## Project structure

```
Data_Security_Analyzer/
├── notebooks/
│   └── intrusion_detection.ipynb   # main analysis (EDA + models + evaluation)
├── src/
│   └── data_loader.py              # NSL-KDD loading + attack-category labels
├── data/                           # dataset (downloaded, gitignored)
├── download_data.py                # fetches NSL-KDD into ./data
├── scanner.py                      # sample service-discovery data as a DataFrame
├── anomaly.py                      # Isolation Forest demo on sample traffic
├── log_parser.py                   # Apache log parsing + brute-force detection
├── password.py                     # password-strength estimate
└── crypto.py                       # MD5 hash test via John the Ripper
```

## Setup

```bash
pip install -r requirements.txt
python download_data.py
jupyter notebook notebooks/intrusion_detection.ipynb
```

The supporting scripts run on their own, e.g. `python log_parser.py`.

> Educational project. The security utilities are intended for your own test
> data and authorized lab environments only. `crypto.py` requires John the
> Ripper and a wordlist installed on the system.

## Results summary

| Model | Accuracy | Precision | Recall |
|-------|----------|-----------|--------|
| Random Forest (supervised) | 0.77 | 0.97 | 0.61 |
| Isolation Forest (unsupervised) | - | 0.93 | 0.71 |

High precision means alerts are trustworthy; the recall gap reflects attack
types that are underrepresented in training. See the notebook for the full
analysis and charts.

## Dataset

NSL-KDD - Tavallaee et al., *A Detailed Analysis of the KDD CUP 99 Data Set*
(IEEE CISDA, 2009).
