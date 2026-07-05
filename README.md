# QuantX

A quantitative finance engine for derivatives pricing, risk analytics, and trading strategy simulation.

QuantX implements mathematical pricing models, stochastic simulations, and portfolio risk management techniques used across quantitative trading environments.

## Features

### Market Analytics
- Historical market data ingestion using Yahoo Finance
- Daily return calculation
- Annualized volatility estimation

### Derivatives Pricing
- Black-Scholes analytical option pricing
- Monte Carlo based stochastic pricing engine
- Vectorized simulation optimization

### Risk Management
- Option Greeks calculation:
  - Delta
  - Gamma
  - Vega
  - Theta
  - Rho

- Historical Value-at-Risk (VaR)
- Expected Shortfall estimation

### Hedging Simulation
- Dynamic delta hedging strategy
- Black-Scholes based option repricing
- Hedge performance evaluation

## Benchmarks

### Monte Carlo Optimization

100,000 simulations with 252 timesteps:

| Method | Runtime |
|---|---|
| Naive Python Simulation | 20.56s |
| NumPy Vectorized Simulation | 0.68s |

Achieved **30.23x faster pricing simulation**.

### Delta Hedging

Real market simulation:

| Portfolio | Volatility |
|---|---|
| Unhedged Option Exposure | 2.0371 |
| Delta Hedged Exposure | 0.0963 |

Reduced option exposure volatility by **95.27%**.

## Tech Stack

- Python
- NumPy
- Pandas
- SciPy
- yFinance

## Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Execute demo:

```bash
python demo.py
```

Run benchmark:

```bash
python -m quantx.utils.benchmark
```
