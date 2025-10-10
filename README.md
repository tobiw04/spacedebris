# 🛰️ slr-orbit-prediction

[![Python]([Python Version](https://img.shields.io/badge/Python-3.12.5-blue?style=flat-square))](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[Last Update](https://img.shields.io/badge/Last_Update-October_2025-lightgrey?style=flat-square)


# Pre installation before running the code
Python version 3.12.5:https://www.python.org/downloads/release/python-3125/ 

Jpype-based wrapper: https://gitlab.orekit.org/orekit/orekit_jpype

Orekit version 12.0.2.0:https://www.orekit.org/news/2024/03/16/orekit-12.0.2-released.html 




---

## 🚀 Name
**slr-orbit-prediction**

---

## 📖 Description

**Orbit Prediction System Using Laser Ranging Data**

Developed by **Team SPACE WOLVES** during the  
**Space Debris Hackathon — TU Berlin & DiGOS (2025)**

This project provides a complete processing pipeline for **orbit determination and prediction using Satellite Laser Ranging (SLR) normal point data**.  
The model estimates satellite state vectors, propagates orbits including **J2 perturbation**, and generates **CPF (Consolidated Prediction Format)** files for ILRS compatibility.

### 🔹 Features
- Robust **CRD/NPT parser** supporting multiple SLR formats.  
- **Least-squares orbit estimation** with outlier rejection (3σ).  
- Dynamic model including **J2 perturbation**.  
- Output generation in **ILRS CPF format**.  
- Residual computation, RMS accuracy metrics, and validation plots.  
- Automatic PDF report generation for hackathon submission.

---

## 🧩 Input and Output Summary

| **Stage** | **Inputs** | **Outputs** | **Purpose** |
|------------|-------------|--------------|--------------|
| **1. Data Loader** | SLR `.npt` or `.crd` files, optional TLE | Parsed range/time dataset, station metadata | Reads and validates input measurements |
| **2. Estimator** | Filtered range–time pairs, station ECEF coordinates | 6D initial state vector (position + velocity) | Fits orbital parameters to measured ranges |
| **3. Propagator** | Initial state vector, perturbation model (2-body or J2) | Time-tagged position/velocity states | Predicts orbit for future epochs |
| **4. Graphical Output** | Predicted and observed data | Residual plots, RMS statistics, CPF text file | Visualization and validation |

---

## 🧱 System Architecture and Workflow

    ┌─────────────────────────┐
    │     Data Loader         │
    │   (CRD / NPT Parser)    │
    └──────────┬──────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │   Estimator Module      │
    │  (Least Squares Fit)    │
    └──────────┬──────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │     Propagator          │
    │ (Two-body + J2 model)   │
    └──────────┬──────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │   Outputs & Reports     │
    │ (RMS, CPF, Plots, PDF)  │
    └─────────────────────────┘

---

## ⚙️ Installation

### Requirements
- Python 3.10 or higher  
- Recommended: Conda or virtualenv environment

### Setup

```bash
# Clone repository
git clone https://github.com/SPACEWOLVES/slr-orbit-prediction.git
cd slr-orbit-prediction

# Create environment
python -m venv venv
source venv/bin/activate   # (or venv\Scripts\activate on Windows)

# Install dependencies
pip install -r requirements.txt
python src/main.py --input data/DIADEME.npt --output output/DIADEME.cpf --station Izana

### Parameters

| Option          | Description                        |
| --------------- | ---------------------------------- |
| `--input`       | Path to the `.npt` or `.crd` file  |
| `--output`      | Output directory for CPF and plots |
| `--station`     | Station coordinates or code        |
| `--propagation` | Choose `two-body` or `j2` model    |
| `--report`      | Generate PDF summary report        |


### Output Files

| File            | Description                        |
| --------------- | ---------------------------------- |
| `*.cpf`         | Predicted orbit in ILRS CPF format |
| `residuals.csv` | Observed–Calculated residuals      |
| `plots/`        | Residual and RMS visualizations    |
| `report.pdf`    | Generated technical report         |

### 🛠️ Environments
conda env export > environment.yml

conda env create -f environment.yml

## 🤝 Support

For issues, please open a GitHub Issue or contact the team via
📧 spacewolves@hackathon.tu-berlin.de

## 🗺️ Roadmap

Implement two-body and J2 propagation
Add ILRS-compatible CPF generation
Build residual plots and RMS computation
Extend to multi-station SLR data
Add atmospheric delay corrections
Integrate SRP and drag models
Real-time Kalman filter orbit estimation
Deploy via web-based interface (FastAPI)

## 🧩 Contributing

We welcome contributions!
To contribute:

Fork the repository

Create a new branch (feature/new-module)

Commit changes

Open a Pull Request

For major changes, please open an issue first to discuss what you’d like to improve.


## 👩‍🚀 Authors and Acknowledgment

Team SPACE WOLVES
Space Debris Hackathon — TU Berlin & DiGOS

Project: Orbit Prediction System Using Laser Ranging Data

Authors:

Ana Oliveira

Hannah Feiler

Jasmin Theobald

Phuong Linh Ngo

Tobias Weise

Special thanks to ILRS and DiGOS GmbH for providing access to SLR data standards and tools.


## 📜 License

This project is licensed under the MIT License


## 📈 Project Status

🟢 Active — under continuous improvement
This project was developed for the Space Debris Hackathon 2025 (TU Berlin & DiGOS)
and is currently being extended for further research and educational use.






