# Brent Oil Price Change Point Detection

This project investigates structural changes in Brent crude oil prices using Bayesian change point detection, statistical analysis, and interactive visualization. It links detected change points to real-world geopolitical and economic events.

---

## 📁 Project Structure

```bash
brent-oil-change-point/
├── data/
│ ├── raw/
│ │ └── brent_events.csv
│ └── brent_events.csv
│ └── events/
│ └── key_events.csv
├── notebooks/
│ ├── 01_data_overview.ipynb
│ ├── 02_time_series_properties.ipynb
│ └── 03_change_point_model.ipynb
├── reports/
│
├── src/
│ ├── data_loader.py
│ ├── analysis.py
│ ├── modeling.py
│ └── analysis.py
│ └── eda.py
├── requirements.txt
├── README.md
```

---

## ✅ Tasks

### Task 1: Exploratory Data Analysis

- Visualize daily, monthly, and yearly Brent price trends.
- Log return computation and stationarity testing using ADF.
- Output plots:
  - Time series trend (1987–2022)
  - Rolling volatility
  - ACF/PACF of returns

📄 Notebook: `notebooks/01_exploratory_data_analysis.ipynb`

---

### Task 2: Change Point Modeling and Insight Generation

- Apply Bayesian change point detection using PyMC3.
- Estimate shift in mean returns using posterior tau (τ).
- Link detected change to closest known geopolitical/economic event.
- Quantify return impact before/after the change.

📄 Notebook: `notebooks/03_change_point_model.ipynb`  
📁 Model: `src/modeling.py`  
📁 Posterior Analysis: `src/analysis.py`

---

## ⚙️ Setup Instructions

### 1. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run notebooks

```bash
jupyter notebook notebooks/
```
