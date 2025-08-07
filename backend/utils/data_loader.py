import pandas as pd

def load_price_data():
    return pd.read_csv('reports/change_point_results.csv')

def load_event_data():
    return pd.read_csv('data/raw/brent_events.csv')