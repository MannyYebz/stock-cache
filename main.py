import redis
import yfinance as yf
import json

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

def get_stock_price(ticker):
    # Check if Reids has the stock price cached
    cached = r.get(ticker)

    if cached:
        print(f"[CACHE HIT] {ticker}: {cached}")
        return json.loads(cached)
    
    # If not, fetch the stock price from Yahoo Finance
    print(f"[CACHE MISS] {ticker}")
    stock = yf.Ticker(ticker)
    info = stock.fast_info

    data = {
        "ticker": ticker,
        "price": info.last_price,
        "currency": info.currency,
        }
    
    #Store in Redis cache for 30 seconds
    r.set(ticker, json.dumps(data), ex=30)

    return data

# Test the function

result = get_stock_price("AAPL")
print(result)