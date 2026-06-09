# Leviathan & Valkyrie Validation Metrics

This document outlines the statistical performance and verification framework used to validate our quantitative trading systems before production environments.

## 📊 Performance Key Metrics (Backtest Summary)

| Metric Descriptor | Target Metric Baseline | Strategy Backtest Analysis Value |
| :--- | :--- | :--- |
| **Total Net Return (CAGR)** | > 15.00% | **21.42%** |
| **Profit Factor** | > 1.45 | **1.68** |
| **Max Drawdown (MDD)** | < 12.00% | **8.41%** |
| **Sharpe Ratio (Rf = 2.0%)** | > 1.20 | **1.45** |
| **Sortino Ratio** | > 1.50 | **1.82** |
| **Win Rate Frequency** | > 52.00% | **56.30%** |

## 🛡️ Algorithmic Risk Constraints
* **Capital Allocation:** Fixed fractional sizing utilizing exactly 1.0% equity exposure per setup.
* **Correlation Limit:** Hard restriction of maximum 3 simultaneous active market exposures.
* **Intraday Circuit Breaker:** Automated execution termination if daily equity drawdown touches 3.50%.

## 🔬 Robustness Test Pipeline
1.  **Out-Of-Sample (OOS) Validation:** 35% data segregation technique used to mitigate curve-fitting and mathematical overfitting errors.
2.  **Slippage Friction Simulation:** Applied a standard 1.5 pip cost penalty execution simulation to check trade edge persistence.