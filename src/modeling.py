# src/modeling.py
import pymc as pm
import numpy as np

def build_single_change_point_model(dates, prices):
    n = len(prices)
    
    with pm.Model() as model:
        # Prior for change point index
        tau = pm.DiscreteUniform("tau", lower=0, upper=n-1)
        
        # Priors for means before and after change point
        mu = pm.Normal("mu", mu=np.mean(prices), sigma=np.std(prices), shape=2)
        
        # Prior for standard deviation
        sigma = pm.HalfNormal("sigma", sigma=np.std(prices))
        
        # Switch between means based on change point
        mu_t = pm.math.switch(tau >= np.arange(n), mu[0], mu[1])
        
        # Likelihood
        obs = pm.Normal("obs", mu=mu_t, sigma=sigma, observed=prices)
        
        # Sample from the posterior
        trace = pm.sample(1000, tune=1000, return_inferencedata=True)
    
    return model, trace