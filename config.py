import os
from dotenv import load_dotenv

load_dotenv()

EXCHANGE_ID = "binance"
INITIAL_CAPITAL = 2000.0
MIN_PROFIT_PCT = 0.3
TRADE_FEE = 0.001
TOP_ROUTES = 10
CYCLE_INTERVAL = 10
BASE_COINS = ["BTC", "ETH", "BNB", "SOL", "XRP", "ADA", "AVAX", "MATIC", "DOT", "LINK"]
START_COIN = "USDT"
