import json
import os
from datetime import datetime
from config import INITIAL_CAPITAL

DATA_FILE = "data/paper_trades.json"

def load_state():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {
        'capital': INITIAL_CAPITAL,
        'total_trades': 0,
        'total_profit_usdt': 0.0,
        'trades': []
    }

def save_state(state):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(state, f, indent=2)

def execute_paper_trade(opportunity):
    state = load_state()
    trade = {
        'timestamp': datetime.utcnow().isoformat(),
        'path': opportunity['path'],
        'usdt_start': state['capital'],
        'usdt_end': opportunity['usdt_end'],
        'profit_usdt': opportunity['profit_usdt'],
        'profit_pct': opportunity['profit_pct'],
    }
    state['capital'] = opportunity['usdt_end']
    state['total_trades'] += 1
    state['total_profit_usdt'] = round(state['total_profit_usdt'] + opportunity['profit_usdt'], 4)
    state['trades'].append(trade)
    save_state(state)
    return trade

def get_summary():
    state = load_state()
    return {
        'capital_actual': state['capital'],
        'capital_inicial': INITIAL_CAPITAL,
        'ganancia_total_usdt': state['total_profit_usdt'],
        'ganancia_total_pct': round(((state['capital'] - INITIAL_CAPITAL) / INITIAL_CAPITAL) * 100, 4),
        'total_trades': state['total_trades'],
    }
