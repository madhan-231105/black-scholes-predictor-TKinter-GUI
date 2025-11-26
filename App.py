import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
import pandas as pd
import math
from scipy.stats import norm
import matplotlib.pyplot as plt

# ---------------------------
# Black-Scholes-Merton Formula (with Dividend Yield)
# ---------------------------
def black_scholes_merton(S, K, T, r, sigma, q):
    try:
        if sigma <= 0 or T <= 0:
            raise ValueError("Volatility and Time must be positive.")
        d1 = (math.log(S / K) + (r - q + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
        d2 = d1 - sigma * math.sqrt(T)

        call = (S * math.exp(-q * T) * norm.cdf(d1)) - (K * math.exp(-r * T) * norm.cdf(d2))
        put = (K * math.exp(-r * T) * norm.cdf(-d2)) - (S * math.exp(-q * T) * norm.cdf(-d1))

        return round(call, 4), round(put, 4)
    except Exception:
        return None, None

# ---------------------------
# Manual Prediction
# ---------------------------
def calculate():
    try:
        S = float(stock_price_entry.get())
        K = float(strike_price_entry.get())
        T = float(time_entry.get())
        r = float(rate_entry.get())
        sigma = float(volatility_entry.get())
        q = float(dividend_yield_entry.get())

        call, put = black_scholes_merton(S, K, T, r, sigma, q)

        if call is None or put is None:
            messagebox.showerror("Calculation Error", "Invalid input values. Ensure σ > 0 and T > 0.")
            return

        call_result_var.set(f"Call Price: ₹{call}")
        put_result_var.set(f"Put Price: ₹{put}")

        if S > K:
            tip = "📈 Consider CALL Option – Stock price is above Strike price."
        elif S < K:
            tip = "📉 Consider PUT Option – Stock price is below Strike price."
        else:
            tip = "⚖️ At-the-money – Both Call and Put could be considered based on trend."

        decision_tip_var.set(tip)

    except ValueError:
        messagebox.showwarning("Input Error", "Please enter valid numeric values.")

# ---------------------------
# CSV Upload and Bulk Predict + Plot
# ---------------------------
def upload_csv():
    global data
    file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if not file_path:
        return

    try:
        df = pd.read_csv(file_path)

        required_cols = {'StockPrice', 'StrikePrice', 'TimeToMaturity', 'RiskFreeRate', 'Volatility', 'DividendYield'}
        if not required_cols.issubset(df.columns):
            messagebox.showerror("CSV Error", f"CSV must contain columns: {', '.join(required_cols)}")
            return

        result_text.delete(1.0, tk.END)

        result_text.insert(tk.END, f"{'S':<10}{'K':<10}{'T':<10}{'r':<10}{'σ':<10}{'q':<10}{'Call':<12}{'Put':<12}{'Tip'}\n")
        result_text.insert(tk.END, "-"*110 + "\n")

        calls, puts, stocks, strikes, maturities, volatilities = [], [], [], [], [], []

        for _, row in df.iterrows():
            S = float(row['StockPrice'])
            K = float(row['StrikePrice'])
            T = float(row['TimeToMaturity'])
            r = float(row['RiskFreeRate'])
            sigma = float(row['Volatility'])
            q = float(row['DividendYield'])

            call, put = black_scholes_merton(S, K, T, r, sigma, q)

            if call is None or put is None:
                continue

            tip = "Call" if S > K else "Put" if S < K else "Neutral"

            result_text.insert(tk.END, f"{S:<10}{K:<10}{T:<10}{r:<10}{sigma:<10}{q:<10}{call:<12}{put:<12}{tip}\n")

            calls.append(call)
            puts.append(put)
            stocks.append(S)
            strikes.append(K)
            maturities.append(T)
            volatilities.append(sigma)

        data = pd.DataFrame({
            'StockPrice': stocks,
            'StrikePrice': strikes,
            'TimeToMaturity': maturities,
            'RiskFreeRate': r,
            'Volatility': volatilities,
            'CallPrice': calls,
            'PutPrice': puts
        })

    except Exception as e:
        messagebox.showerror("CSV Error", str(e))

# ---------------------------
# Plot Generation
# ---------------------------
def generate_plot():
    global data

    if data is None:
        messagebox.showerror("Data Error", "Please upload a CSV first.")
        return

    plot_type = plot_menu.get()

    plt.figure(figsize=(10, 6))

    if plot_type == "Call vs Stock Price":
        plt.plot(data['StockPrice'], data['CallPrice'], label='Call Price', marker='o')
        plt.xlabel('Stock Price (S)')
        plt.ylabel('Call Option Price')
    elif plot_type == "Put vs Stock Price":
        plt.plot(data['StockPrice'], data['PutPrice'], label='Put Price', marker='x')
        plt.xlabel('Stock Price (S)')
        plt.ylabel('Put Option Price')
    elif plot_type == "Call vs Strike Price":
        plt.plot(data['StrikePrice'], data['CallPrice'], label='Call Price', marker='o')
        plt.xlabel('Strike Price (K)')
        plt.ylabel('Call Option Price')
    elif plot_type == "Put vs Strike Price":
        plt.plot(data['StrikePrice'], data['PutPrice'], label='Put Price', marker='x')
        plt.xlabel('Strike Price (K)')
        plt.ylabel('Put Option Price')
    elif plot_type == "Call vs Time to Maturity":
        plt.plot(data['TimeToMaturity'], data['CallPrice'], label='Call Price', marker='o')
        plt.xlabel('Time to Maturity (T)')
        plt.ylabel('Call Option Price')
    elif plot_type == "Put vs Time to Maturity":
        plt.plot(data['TimeToMaturity'], data['PutPrice'], label='Put Price', marker='x')
        plt.xlabel('Time to Maturity (T)')
        plt.ylabel('Put Option Price')
    elif plot_type == "Call vs Volatility":
        plt.plot(data['Volatility'], data['CallPrice'], label='Call Price', marker='o')
        plt.xlabel('Volatility (σ)')
        plt.ylabel('Call Option Price')
    elif plot_type == "Put vs Volatility":
        plt.plot(data['Volatility'], data['PutPrice'], label='Put Price', marker='x')
        plt.xlabel('Volatility (σ)')
        plt.ylabel('Put Option Price')

    plt.title(f"{plot_type} vs Option Price")
    plt.legend()
    plt.grid(True)
    plt.show()

# ---------------------------
# Clear Fields
# ---------------------------
def clear_fields():
    stock_price_entry.delete(0, tk.END)
    strike_price_entry.delete(0, tk.END)
    time_entry.delete(0, tk.END)
    rate_entry.delete(0, tk.END)
    volatility_entry.delete(0, tk.END)
    dividend_yield_entry.delete(0, tk.END)
    call_result_var.set("")
    put_result_var.set("")
    decision_tip_var.set("")
    result_text.delete(1.0, tk.END)

# ---------------------------
# GUI Setup
# ---------------------------
root = tk.Tk()
root.title("Black-Scholes Option premium Predictor")
root.geometry("650x900")
root.config(bg="#f4f4f4")

tk.Label(root, text="📊 Black-Scholes Option premium Predictor", font=("Arial", 16, "bold"), bg="#f4f4f4", fg="#333").pack(pady=10)

# Input Fields
tk.Label(root, text="Stock Price (S₀):", bg="#f4f4f4").pack()
stock_price_entry = tk.Entry(root)
stock_price_entry.pack()
tk.Label(root, text="Example: 1000", bg="#f4f4f4", fg="gray").pack()

tk.Label(root, text="Strike Price (K):", bg="#f4f4f4").pack()
strike_price_entry = tk.Entry(root)
strike_price_entry.pack()
tk.Label(root, text="Example: 950", bg="#f4f4f4", fg="gray").pack()

tk.Label(root, text="Time to Maturity (T in years):", bg="#f4f4f4").pack()
time_entry = tk.Entry(root)
time_entry.pack()
tk.Label(root, text="Example: 2", bg="#f4f4f4", fg="gray").pack()

tk.Label(root, text="Risk-Free Rate (r):", bg="#f4f4f4").pack()
rate_entry = tk.Entry(root)
rate_entry.pack()
tk.Label(root, text="Example: 0.05", bg="#f4f4f4", fg="gray").pack()

tk.Label(root, text="Volatility (σ):", bg="#f4f4f4").pack()
volatility_entry = tk.Entry(root)
volatility_entry.pack()
tk.Label(root, text="Example: 0.2", bg="#f4f4f4", fg="gray").pack()

tk.Label(root, text="Dividend Yield (q):", bg="#f4f4f4").pack()
dividend_yield_entry = tk.Entry(root)
dividend_yield_entry.pack()
tk.Label(root, text="Example: 0.03", bg="#f4f4f4", fg="gray").pack()

# Results
call_result_var = tk.StringVar()
put_result_var = tk.StringVar()
decision_tip_var = tk.StringVar()

tk.Label(root, textvariable=call_result_var, bg="#f4f4f4", font=("Arial", 12)).pack(pady=5)
tk.Label(root, textvariable=put_result_var, bg="#f4f4f4", font=("Arial", 12)).pack(pady=5)
tk.Label(root, textvariable=decision_tip_var, bg="#f4f4f4", font=("Arial", 12, "italic")).pack(pady=5)

# Button Frame for horizontal layout
button_frame = tk.Frame(root, bg="#f4f4f4")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Calculate", bg="#4CAF50", fg="white", command=calculate).pack(side="left", padx=5)
tk.Button(button_frame, text="Clear", bg="#f44336", fg="white", command=clear_fields).pack(side="left", padx=5)
tk.Button(button_frame, text="Upload CSV & Predict", bg="#2196F3", fg="white", command=upload_csv).pack(side="left", padx=5)

plot_menu = tk.StringVar(root)
plot_menu.set("Call vs Stock Price")
plot_options = ["Call vs Stock Price", "Put vs Stock Price", "Call vs Strike Price", "Put vs Strike Price", 
                "Call vs Time to Maturity", "Put vs Time to Maturity", "Call vs Volatility", "Put vs Volatility"]
tk.OptionMenu(button_frame, plot_menu, *plot_options).pack(side="left", padx=5)

tk.Button(button_frame, text="Generate Plot", bg="#673AB7", fg="white", command=generate_plot).pack(side="left", padx=5)

# ScrolledText for CSV Output
result_text = ScrolledText(root, height=15, width=120)
result_text.pack(pady=10)

root.mainloop()
