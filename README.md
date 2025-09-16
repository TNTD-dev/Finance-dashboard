## Financial Dashboard

Actionable stock analytics with Python, Plotly, and Streamlit. Fetch market data (yfinance), visualize with interactive charts, compute technical indicators, and prototype simple strategies.

### Features
- Interactive charts: line, candlestick + volume, moving averages
- Supports both single-index and MultiIndex DataFrames from yfinance
- Technical indicators ready to extend (RSI, MACD, Bollinger)
- Simple moving average helper and plotting utilities in `finacial.py`
- Streamlit app scaffold (`app.py`) for quick dashboards

### Project Structure
```
finacial-dashboard/
  ├─ finacial-eda.ipynb        # exploratory notebook
  ├─ finacial.py               # reusable module (data + indicators + plots)
  ├─ app.py                    # Streamlit app (UI)
  ├─ requirements.txt          # Python dependencies
  └─ README.md                 # this file
```

### Requirements
- Python 3.10+
- Windows PowerShell (for the commands below) or your preferred shell

### Quickstart
1) Clone and create a virtual environment
```
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

2) Run the Streamlit app
```
streamlit run app.py
```

3) Use the module in Python
```
python
>>> from finacial import get_data, add_moving_average, plot_figure
>>> df = get_data("AAPL", "2024-01-01", "2025-09-16")
>>> df = add_moving_average(df, window=20, ticker="AAPL")
>>> fig = plot_figure(df, "AAPL")
>>> fig.show()
```

### Virtual Environment Tips (Windows PowerShell)
```
python -m venv .venv
./.venv/Scripts/Activate.ps1
deactivate
# If policy blocks activation (first time only):
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Configuration
- Tickers: set in the UI (Streamlit) or function arguments when using `finacial.py` directly.
- Date range: pass `start` and `end` to `get_data(ticker, start, end)`.
- Moving average window: pass `window` to `add_moving_average`.

### Usage Notes
- yfinance now defaults to `auto_adjust=True`. Adjust if you need raw prices.
- The module functions handle both single-index and MultiIndex (e.g. `('Close','AAPL')`) columns.
- When using MultiIndex, moving average is stored under `('MA', ticker)`; for single-index, under `'MA'`.

### Extending (Indicators)
You can quickly add RSI/MACD/Bollinger using `pandas-ta` or pandas:
```
pip install pandas-ta
```
Then in your code:
```
import pandas_ta as ta

close = df[('Close', ticker)] if ('Close', ticker) in df.columns else df['Close']
df['RSI'] = ta.rsi(close, length=14)
macd = ta.macd(close)
df['MACD'], df['MACD_signal'], df['MACD_hist'] = macd['MACD_12_26_9'], macd['MACDs_12_26_9'], macd['MACDh_12_26_9']
```

### Troubleshooting
- Plotly in notebooks: if you see `nbformat>=4.2.0 is not installed`, install it:
```
pip install nbformat>=4.2.0 ipython
```
- Streamlit cannot import module: ensure you activated the correct venv before running `streamlit run app.py`.
- Data columns mismatch (MultiIndex vs single): print `df.columns` and adapt selector (`('Close', ticker)` vs `'Close'`).

### Roadmap
- Add technical indicator panels (RSI/MACD/Bollinger)
- Add candlestick + volume layout in the app
- Portfolio/watchlist with P/L and allocation pie
- Simple backtests (e.g., MA crossover), metrics (win-rate, CAGR, max drawdown)
- Caching and local Parquet store for faster reloads
- Deployment (Streamlit Cloud / Docker)

### Contributing
1. Fork the repo and create a feature branch
2. Write clear, readable code (type hints, docstrings)
3. Add usage examples/tests where possible
4. Open a PR describing changes and screenshots if UI-related

### License
MIT License © 2025


