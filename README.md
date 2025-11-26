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

You can upload a CSV file to automatically compute:

- Call Price  
- Put Price  
- Delta  
- Full dataset with options outputs  

The CSV **must contain these exact columns**:
### ✅ **Example CSV (sample data)**




