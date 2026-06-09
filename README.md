# Quantitative Trading & Algorithmic Finance Portfolio

Welcome to my quantitative finance repository. This project aggregates the trading systems, data analysis pipelines, and automation tools I have developed, focusing on statistical analysis, backtesting, and live execution infrastructure.

## 🚀 Systems & Strategies Overview

### 1. Valkyrie (Breakout Strategy)
* **Type:** Momentum / Breakout
* **Objective:** Capturing strong directional movements following periods of low volatility or key structural breaks.
* **Status:** Backtested and validated.
* **Key Features:** Automated risk management, dynamic position sizing based on volatility, and trailing stop logic.

### 2. Leviathan (Mean Reversion Bot)
* **Type:** Statistical Arbitrage / Mean Reversion
* **Objective:** Exploiting short-term price deviations from historical averages or mathematical thresholds.
* **Status:** Optimized for live environment migration.
* **Key Features:** Real-time z-score calculation, multi-timeframe correlation filters, and strict drawdown controls.

---

## 🛠️ Tech Stack & Architecture

* **Programming Languages:** Python, Pine Script
* **Data Analysis & Modeling:** Pandas, NumPy, Vectorbt / Backtrader (or your preferred backtesting framework)
* **Market Data APIs:** yfinance, MetaTrader 5 API
* **Environment & Execution:** Anaconda/Spyder IDE, MetaTrader 5 (MT5), VPS hosting for 24/7 automated operations.

---

## 📊 Repository Structure

* `/strategies`: Source code, logic, and backtesting parameters for **Valkyrie** and **Leviathan**.
* `/research-and-analysis`: Jupyter Notebooks and Python scripts handling historical data extraction, statistical analysis, and strategy hypothesis validation.
* `/deployment`: Integration scripts for MetaTrader 5 and documentation regarding Virtual Private Server (VPS) live deployment.

---

## 📈 Performance & Validation Methodology
All strategies undergo a rigorous validation pipeline:
1.  **In-Sample Backtesting:** Historical parameter optimization.
2.  **Out-of-Sample Testing:** Forward testing simulation to prevent overfitting.
3.  **Risk Metrics Evaluation:** Deep focus on Max Drawdown, Sharpe Ratio, Profit Factor, and win-rate stability across different market regimes.

---
*Disclaimer: All code and analysis in this repository are for educational and research purposes only. Past performance is not indicative of future results.*