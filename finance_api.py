import yfinance as yf


def get_gold_price():

    gold = yf.Ticker("GC=F")

    data = gold.history(period="1d")

    return float(data["Close"].iloc[-1])


def get_nifty():

    nifty = yf.Ticker("^NSEI")

    data = nifty.history(period="1d")

    return float(data["Close"].iloc[-1])


def get_stock(symbol):

    stock = yf.Ticker(symbol)

    data = stock.history(period="1d")

    return float(data["Close"].iloc[-1])