import yfinance as yf
import plotly.graph_objects as go

def gold_chart():

    gold = yf.download("GC=F", period="6mo")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=gold.index,
            y=gold["Close"],
            mode="lines",
            name="Gold Price"
        )
    )

    fig.update_layout(
        title="Gold Price Trend",
        xaxis_title="Date",
        yaxis_title="Price"
    )

    return fig


def nifty_chart():

    nifty = yf.download("^NSEI", period="6mo")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=nifty.index,
            y=nifty["Close"],
            mode="lines",
            name="Nifty"
        )
    )

    fig.update_layout(
        title="Nifty 50 Trend"
    )

    return fig