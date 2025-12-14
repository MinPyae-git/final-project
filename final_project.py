import tkinter as tk
import requests
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

USDT_TO_THB = 35  


class BinanceAPI:
    BASE_URL = "https://api.binance.com/api/v3/klines"

    @staticmethod
    def get_klines(symbol="BTCUSDT", interval="1m", limit=60):
        params = {
            "symbol": symbol,
            "interval": interval,
            "limit": limit
        }
        r = requests.get(BinanceAPI.BASE_URL, params=params, timeout=10)
        r.raise_for_status()
        return r.json()



class CandlestickChart:
    def __init__(self, parent):
        self.parent = parent
        self.interval = "1m"

        self.figure, self.ax = plt.subplots(figsize=(7, 4))
        self.figure.patch.set_facecolor("#0f0f0f")
        self.ax.set_facecolor("#0f0f0f")

        self.canvas = FigureCanvasTkAgg(self.figure, master=parent)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.draw_chart()

    def set_interval(self, interval):
        self.interval = interval
        self.draw_chart()

    def draw_chart(self):
        self.ax.clear()

        try:
            data = BinanceAPI.get_klines(interval=self.interval)
        except Exception:
            self.ax.text(0.5, 0.5, "API Error",
                         color="red", fontsize=16,
                         ha="center", va="center",
                         transform=self.ax.transAxes)
            self.canvas.draw()
            return

        opens, highs, lows, closes, volumes = [], [], [], [], []

        for c in data:
            opens.append(float(c[1]) * USDT_TO_THB)
            highs.append(float(c[2]) * USDT_TO_THB)
            lows.append(float(c[3]) * USDT_TO_THB)
            closes.append(float(c[4]) * USDT_TO_THB)
            volumes.append(float(c[5]))

        x = np.arange(len(opens))

        for i in range(len(opens)):
            color = "#00ff6a" if closes[i] >= opens[i] else "#ff3b3b"

            self.ax.plot([x[i], x[i]], [lows[i], highs[i]],
                         color=color, linewidth=1)

            self.ax.bar(
                x[i],
                abs(closes[i] - opens[i]),
                bottom=min(opens[i], closes[i]),
                width=0.6,
                color=color
            )

        # Styling
        self.ax.set_title("USDT / THB", color="#00ff6a", fontsize=16)
        self.ax.tick_params(colors="white", labelsize=9)
        self.ax.grid(color="#222222", linewidth=0.5)
        self.ax.set_ylabel("Price (THB)", color="white")

        for spine in self.ax.spines.values():
            spine.set_color("#555555")

        self.canvas.draw()



class CryptoDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Crypto Dashboard")
        self.root.geometry("1200x650")
        self.root.configure(bg="#0f0f0f")

        self.create_header()
        self.create_main()

    def create_header(self):
        header = tk.Frame(self.root, bg="#bfbfbf", height=60)
        header.pack(fill=tk.X)

        tk.Label(header, text="Crypto Dashboard",
                 bg="#bfbfbf", fg="#00cc44",
                 font=("Arial", 22, "bold")).pack(
            side=tk.LEFT, padx=20, pady=10)

    def create_main(self):
        main = tk.Frame(self.root, bg="#0f0f0f")
        main.pack(fill=tk.BOTH, expand=True, padx=80, pady=30)

        tk.Label(main, text="USDT/THB",
                 bg="#0f0f0f", fg="#00ff6a",
                 font=("Arial", 20, "bold")).pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(main, bg="#0f0f0f")
        btn_frame.pack(pady=10)

        self.chart = CandlestickChart(main)

        for tf in ["1m", "5m", "15m", "1h"]:
            tk.Button(
                btn_frame,
                text=tf,
                width=6,
                bg="#1e1e1e",
                fg="white",
                activebackground="#00ff6a",
                command=lambda t=tf: self.chart.set_interval(t)
            ).pack(side=tk.LEFT, padx=5)



if __name__ == "__main__":
    root = tk.Tk()
    CryptoDashboard(root)
    root.mainloop()
