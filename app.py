import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# ---------------------------
# Hàm lấy dữ liệu
# ---------------------------
@st.cache_data
def get_data(ticker, start, end):
    df = yf.download(ticker, start=start, end=end)
    return df

# ---------------------------
# Hàm tính MA
# ---------------------------
def add_moving_average(df, window=20):
    df[("MA", ticker)] = df[('Close', ticker)].rolling(window=window).mean()
    return df

# ---------------------------
# Hàm vẽ biểu đồ
# ---------------------------
def plot_figure(df, ticker, ma_window=None):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index, y=df[('Close', ticker)],
        name='Close', line=dict(color='blue')
    ))
    if ma_window and ("MA", ticker) in df:
        fig.add_trace(go.Scatter(
            x=df.index, y=df[("MA", ticker)],
            name=f"MA{ma_window}", line=dict(color='red')
        ))
    fig.update_layout(
        title=f'{ticker} Price and Moving Average',
        xaxis_title='Date',
        yaxis_title='Price'
    )
    return fig

# ---------------------------
# Giao diện Streamlit
# ---------------------------
st.title("📊 Financial Data Dashboard")

# Sidebar chọn tham số
ticker = st.sidebar.text_input("Nhập mã cổ phiếu (VD: AAPL, MSFT, TSLA, VIC.VN):", "AAPL")
start = st.sidebar.date_input("Ngày bắt đầu", pd.to_datetime("2024-01-01"))
end = st.sidebar.date_input("Ngày kết thúc", pd.to_datetime("today"))
ma_window = st.sidebar.slider("Moving Average Window", 5, 60, 20)

# Lấy dữ liệu
if ticker:
    df = get_data(ticker, start, end)
    if not df.empty:
        df = add_moving_average(df, ma_window)
        st.write(f"### Dữ liệu {ticker}")
        st.dataframe(df.tail())

        # Vẽ chart
        fig = plot_figure(df, ticker, ma_window)
        st.plotly_chart(fig, use_container_width=True)

        # Nút tải xuống
        csv = df.to_csv().encode('utf-8')
        st.download_button("📥 Tải CSV", csv, f"{ticker}_data.csv", "text/csv")
    else:
        st.error("⚠️ Không lấy được dữ liệu. Kiểm tra lại mã cổ phiếu!")
