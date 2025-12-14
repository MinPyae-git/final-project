final_project_crypto/
│
├── final_project.py
└── README.md
# Crypto Dashboard

A desktop-based cryptocurrency dashboard developed using Python.  
This project visualizes real-time cryptocurrency price data with a clean, dark-themed interface inspired by professional trading platforms.


## Features

- Candlestick chart visualization
- Timeframe selection buttons (1m, 5m, 15m, 1h)
- Dark UI inspired by trading dashboards
- Real-time data fetched from Binance API
- Price displayed in THB (Thai Baht)


## Technologies Used

- Python 3
- Tkinter (GUI)
- Matplotlib (Charting)
- Requests (API calls)
- Binance REST API


## How the System Works

Binance does not provide direct candlestick data for the USDT/THB trading pair.  
To address this limitation, the system retrieves BTC/USDT candlestick data from the Binance API and converts the price values into THB using a fixed exchange rate.


## How to Run the Project

1. Install required libraries:
```bash
pip install matplotlib requests
python final_project.py
