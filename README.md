# 📈 Black-Scholes Option Premium Predictor & Risk Management Toolkit

A complete Python toolkit that implements **Black-Scholes-Merton (BSM)** option pricing, **Greeks calculation**, **risk-management tools such as delta-hedging**, and a **Tkinter-based GUI** for interactive option premium prediction.

This project is perfect for:
- Finance & Quantitative Analysis students  
- Traders exploring options pricing  
- Python developers learning financial modeling  
- Academic submissions & data analysis work  

---

## 🚀 Key Features

### 🎯 **1. Black-Scholes-Merton Pricing**
Supports **European Call & Put options**, including **continuous dividend yield (q)**.

✔ Call / Put premium calculation  
✔ Uses scipy’s `norm.cdf`  
✔ Full error handling (σ > 0, T > 0 required)

---

### 🔢 **2. Option Greeks (Risk Metrics)**  
Greeks implemented:

| Greek | Meaning |
|-------|---------|
| **Delta** | Sensitivity to stock price |
| **Gamma** | Sensitivity of delta |
| **Vega** | Sensitivity to volatility |
| **Theta** | Time decay |
| **Rho** | Sensitivity to interest rate |

✔ Used for hedging and risk-management  
✔ Supports both call & put delta  

---

### 🧮 **3. Delta-Hedging Simulator**  
A simple, educational, **discrete delta-hedging model**:

- Simulates hedging across a **spot price path**
- Rebalances shares to remain **delta-neutral**
- Returns **PnL, hedge positions, option values**

Useful for understanding:
- Hedging mechanics  
- Why continuous rebalancing matters  
- How volatility affects hedging performance  

---

### 📊 **4. CSV Batch Prediction**
Upload a CSV like:
StockPrice,StrikePrice,TimeToMaturity,RiskFreeRate,Volatility,DividendYield
100,90,1,0.05,0.2,0.02
120,100,0.5,0.04,0.25,0.01
80,85,1.5,0.03,0.3,0.015
150,140,2,0.06,0.22,0.025
90,95,0.8,0.045,0.18,0.02

