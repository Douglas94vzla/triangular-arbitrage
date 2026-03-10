import ccxt
from config import EXCHANGE_ID

def get_exchange():
    exchange = getattr(ccxt, EXCHANGE_ID)({
        'enableRateLimit': True,
    })
    return exchange

def load_markets(exchange):
    markets = exchange.load_markets()
    return markets

def get_ticker_prices(exchange):
    tickers = exchange.fetch_tickers()
    prices = {}
    for symbol, data in tickers.items():
        if data['bid'] and data['ask']:
            prices[symbol] = {
                'bid': data['bid'],
                'ask': data['ask'],
            }
    return prices
