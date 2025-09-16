## Financial Data Dashboard

Beautiful, fast, and extensible stock analytics with Python, Plotly, and Streamlit.

![Demo](assets/demo.png)

### Highlights
- Interactive charts: line, candlestick + volume, moving averages (MA)
- yfinance data, works with single-index and MultiIndex columns
- Clean module `finacial.py` (logic) + `app.py` (UI)

### Project Structure
```
finacial-dashboard/
  ├─ finacial-eda.ipynb        # exploratory notebook
  ├─ finacial.py               # reusable module (data + indicators + plots)
  ├─ app.py                    # Streamlit app (UI)
  ├─ requirements.txt          # Python dependencies
  └─ README.md                 # this file
```

### Quickstart
```
python -m venv .venv
./.venv/Scripts/Activate.ps1   # Windows PowerShell
pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Use as a library:
```
from finacial import get_data, add_moving_average, plot_figure

df = get_data("AAPL", "2024-01-01", "2025-09-16")
df = add_moving_average(df, window=20, ticker="AAPL")
fig = plot_figure(df, "AAPL")
fig.show()
```

### Tips
- If activation is blocked: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
- MultiIndex vs single-index: check `df.columns`; MA is saved as `('MA', ticker)` or `'MA'`
- Plotly in notebooks needs: `pip install nbformat ipython`

### Usage Notes
- yfinance defaults to `auto_adjust=True`. Adjust if you need raw prices.
- Handles both single-index and MultiIndex (e.g. `('Close','AAPL')`).
- MA column: `('MA', ticker)` or `'MA'`.

### Extending (Indicators)
Quickly add RSI/MACD/Bollinger using `pandas-ta` or pandas:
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
- Plotly in notebooks: `pip install nbformat ipython`
- Streamlit import error: activate the correct venv before `streamlit run app.py`.
- Columns mismatch: print `df.columns` and adapt selector.

### Roadmap
- RSI/MACD/Bollinger panels, candlestick + volume, simple backtests
- Portfolio/watchlist, caching/export, deployment (Streamlit Cloud / Docker)

### License
MIT © 2025


