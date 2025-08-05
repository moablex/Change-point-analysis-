**Task 1: Laying the Foundation for Analysis**

---

### 1. Define the Data Analysis Workflow

1. **Data Acquisition**

   - Obtain `brent_daily_1987-2022.csv`.
   - Create `key_events.csv` with columns: `event_name`, `start_date`, `category`, `description`, `source_url`.

2. **Data Preparation & Cleaning**

   - Parse `Date` into `datetime` objects in Python.
   - Check for missing or duplicated dates; impute or drop if needed.
   - Ensure `Price` is numeric; handle outliers.

3. **Exploratory Data Analysis**

   - Plot raw price series over time.
   - Compute and plot log returns: `log(P_t) - log(P_{t-1})`.
   - Test stationarity (ADF test) and annotate major shifts.

4. **Change Point Model Planning**

   - Choose model form: mean shifts vs. volatility shifts.
   - Define priors for switch point(s) and parameters.
   - Sketch modeling workflow (PyMC3 model building).

5. **Event Data Integration**

   - Load `key_events.csv`.
   - Align events with time series dates (tolerance ±3 days).
   - Prepare for hypothesis association in Task 2.

6. **Assumptions & Limitations**

   - Correlation vs.
     causation: change point detection finds statistical breaks but does not prove causality.
   - Data coverage ends on 30 September 2022; excludes recent 2023–25 events.
   - Daily frequency may miss intraday shocks.

7. **Communication Plan**

   - **Interim Report**: Word doc (1–2 pages) summarizing steps, sample plots, event table.
   - **Final Report**: PDF or Medium blog post with narrative and visuals.
   - **Dashboard**: React+Flask app to deliver interactive exploration.

---

### 2. Understanding the Model and Data

#### 2.1. Time Series Properties

1. **Trend**: Visual inspection of increasing/decreasing regime over 35 years.
2. **Seasonality**: Likely minimal; oil price largely driven by events, not calendar cycles.
3. **Stationarity**:

   - Perform Augmented Dickey–Fuller (ADF) test on prices and log returns.
   - Expect non-stationarity in raw prices; log returns often stationary.

_How these inform modeling:_ Bayesian CP models assume identically distributed segments; log returns meet stationarity requirement better, so we will apply CP detection on returns.

#### 2.2. Purpose of Change Point Models

- **Detect structural breaks** in mean or volatility of a time series without specifying break dates a priori.
- **Bayesian approach** yields full posterior distributions over change point locations and segment parameters.

**Expected Outputs**:

- Posterior distribution of switch point(s) $\tau$.
- Segment-specific parameters (means $\mu_1,\mu_2,\ldots$, volatilities).
- Uncertainty quantification (credible intervals).

**Limitations**:

- Detects correlation shifts but cannot confirm causality.
- Multiple change points require more complex models and risk of overfitting.
- Sensitive to prior choices and data preprocessing.

---

**Next Steps**:

- Finalize and populate `key_events.csv` with 10–15 events and sources.
- Complete notebooks `01_data_overview.ipynb` and `02_time_series_properties.ipynb` by EDA deadline.
- Draft interim report (`reports/interim_task1.docx`) with workflow outline and preliminary figures.
