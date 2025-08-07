# src/data_loader.py
import pandas as pd

def load_brent_data(filepath):
    """Load and preprocess Brent oil price data."""
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'], format='mixed', errors='coerce')
    df = df.dropna(subset=['Date', 'Price'])
    return df

def load_events_data(filepath):
    """Load historical event data."""
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df = df.dropna(subset=['Date'])
    return df