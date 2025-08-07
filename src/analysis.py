# src/analysis.py
import numpy as np
import pandas as pd

from datetime import timedelta

def associate_events(trace, dates, df_events, window_days=5):
    """
    Associates change point with nearby events.
    """
    cp_idx = int(trace.posterior['tau'].mean().item())
    cp_date = pd.to_datetime(dates[cp_idx])

    df_events['Date'] = pd.to_datetime(df_events['Date'])

    # Filter events near the change point
    nearby_events = df_events[
        (df_events['Date'] >= cp_date - timedelta(days=window_days)) &
        (df_events['Date'] <= cp_date + timedelta(days=window_days))
    ]

    # ✅ Rename column for consistency
    if 'Title' in nearby_events.columns:
        nearby_events = nearby_events.rename(columns={'Title': 'Event'})

    return cp_date, nearby_events

def calculate_impact(trace, prices):
    mu_samples = trace.posterior['mu'].values
    mean_before = mu_samples[:, :, 0].mean()
    mean_after = mu_samples[:, :, 1].mean()
    impact = ((mean_after - mean_before) / mean_before) * 100
    return impact