# src/analysis.py
import numpy as np
import pandas as pd

def associate_events(trace, dates, df_events):
    tau_samples = trace.posterior['tau'].values.flatten()
    change_point_idx = int(np.median(tau_samples))
    change_point_date = dates[change_point_idx]
    window = pd.Timedelta(days=7)
    event_dates = df_events['Date']
    events_nearby = df_events[(event_dates >= change_point_date - window) & 
                              (event_dates <= change_point_date + window)]
    return change_point_date, events_nearby

def calculate_impact(trace, prices):
    mu_samples = trace.posterior['mu'].values
    mean_before = mu_samples[:, :, 0].mean()
    mean_after = mu_samples[:, :, 1].mean()
    impact = ((mean_after - mean_before) / mean_before) * 100
    return impact