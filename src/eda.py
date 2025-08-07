import matplotlib.pyplot as plt
import numpy as np
from statsmodels.tsa.stattools import adfuller

def plot_time_series(df):
    """Plot the Brent oil price series."""
    plt.figure(figsize=(12, 6))
    plt.plot(df['Date'], df['Price'], label='Brent Oil Price', color='#1f77b4')
    plt.title('Brent Oil Prices (1987-2022)')
    plt.xlabel('Date')
    plt.ylabel('Price (USD)')
    plt.legend()
    plt.show()

def plot_log_returns(df):
    """Plot log returns of Brent oil prices."""
    log_returns = np.log(df['Price']).diff().dropna()
    plt.figure(figsize=(12, 6))
    plt.plot(df['Date'][1:], log_returns, label='Log Returns', color='#ff7f0e')
    plt.title('Log Returns of Brent Oil Prices')
    plt.xlabel('Date')
    plt.ylabel('Log Returns')
    plt.legend()
    plt.show()

def test_stationarity(df):
    """Perform ADF test for stationarity."""
    result = adfuller(df['Price'])
    print(f'ADF Statistic: {result[0]}')
    print(f'p-value: {result[1]}')
    print('Stationary' if result[1] < 0.05 else 'Non-stationary')