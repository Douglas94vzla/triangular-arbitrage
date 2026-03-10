from config import BASE_COINS, START_COIN, TRADE_FEE, MIN_PROFIT_PCT

def build_routes(prices, base_coins):
    routes = []
    for coin_a in base_coins:
        for coin_b in base_coins:
            if coin_a == coin_b:
                continue
            pair1 = f"{coin_a}/USDT"
            pair2 = f"{coin_b}/{coin_a}"
            pair3 = f"{coin_b}/USDT"
            if pair1 in prices and pair2 in prices and pair3 in prices:
                routes.append({
                    'path': [START_COIN, coin_a, coin_b, START_COIN],
                    'pairs': [pair1, pair2, pair3],
                    'directions': ['buy', 'buy', 'sell'],
                })
    return routes

def calculate_profit(route, prices, capital):
    pairs = route['pairs']
    directions = route['directions']
    amount = capital
    try:
        for i, pair in enumerate(pairs):
            direction = directions[i]
            p = prices[pair]
            if direction == 'buy':
                price = p['ask']
                amount = (amount / price) * (1 - TRADE_FEE)
            else:
                price = p['bid']
                amount = (amount * price) * (1 - TRADE_FEE)
        profit_pct = ((amount - capital) / capital) * 100
        return round(profit_pct, 4), round(amount, 4)
    except Exception:
        return None, None

def find_opportunities(prices, capital):
    routes = build_routes(prices, BASE_COINS)
    opportunities = []
    for route in routes:
        profit_pct, usdt_final = calculate_profit(route, prices, capital)
        if profit_pct is None:
            continue
        if profit_pct >= MIN_PROFIT_PCT:
            opportunities.append({
                'path': ' -> '.join(route['path']),
                'pairs': route['pairs'],
                'profit_pct': profit_pct,
                'usdt_start': capital,
                'usdt_end': usdt_final,
                'profit_usdt': round(usdt_final - capital, 4),
            })
    opportunities.sort(key=lambda x: x['profit_pct'], reverse=True)
    return opportunities
