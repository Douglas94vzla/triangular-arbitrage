import os
import csv
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

LOG_FILE = "logs/arbitrage_log.csv"

def setup_log():
    os.makedirs("logs", exist_ok=True)
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['timestamp', 'path', 'profit_pct', 'profit_usdt', 'capital_after'])

def log_trade(trade):
    with open(LOG_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            trade['timestamp'],
            trade['path'],
            trade['profit_pct'],
            trade['profit_usdt'],
            trade['usdt_end'],
        ])

def print_opportunity(opp, rank=1):
    print(f"{Fore.CYAN}#{rank} {opp['path']}")
    print(f"    Profit: {Fore.GREEN}{opp['profit_pct']}%  |  +${opp['profit_usdt']} USDT")

def print_trade(trade):
    print(f"\n{Fore.YELLOW}>>> TRADE EJECUTADO (paper)")
    print(f"    Ruta: {trade['path']}")
    print(f"    Capital antes: ${trade['usdt_start']}")
    print(f"    Capital después: ${trade['usdt_end']}")
    print(f"    Ganancia: {Fore.GREEN}+${trade['profit_usdt']} ({trade['profit_pct']}%)")

def print_summary(summary):
    print(f"\n{Fore.MAGENTA}{'='*50}")
    print(f"  RESUMEN PAPER TRADING")
    print(f"  Capital inicial:  ${summary['capital_inicial']}")
    print(f"  Capital actual:   ${summary['capital_actual']}")
    print(f"  Ganancia total:   ${summary['ganancia_total_usdt']} ({summary['ganancia_total_pct']}%)")
    print(f"  Total trades:     {summary['total_trades']}")
    print(f"{'='*50}{Style.RESET_ALL}\n")

def print_cycle(cycle_num, opportunities_found):
    ts = datetime.utcnow().strftime("%H:%M:%S")
    if opportunities_found:
        print(f"{Fore.GREEN}[{ts}] Ciclo #{cycle_num} — {opportunities_found} oportunidades encontradas")
    else:
        print(f"{Fore.RED}[{ts}] Ciclo #{cycle_num} — Sin oportunidades (profit < 0.3%)")
