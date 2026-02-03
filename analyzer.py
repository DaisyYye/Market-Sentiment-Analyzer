from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import yfinance as yf

analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    # compound score: -1 (bearish) to 1 (bullish)
    return analyzer.polarity_scores(text)['compound']

def get_market_price(ticker="BTC-USD"):
    data = yf.Ticker(ticker)
    return data.history(period="1d")['Close'].iloc[-1]

def generate_advice(score):
    if score >= 0.5:
        return "STRONG BUY"
    elif score > 0.1:
        return "LEAN BULLISH"
    elif score <= -0.5:
        return "STRONG SELL"
    else:
        return "NEUTRAL / HOLD"