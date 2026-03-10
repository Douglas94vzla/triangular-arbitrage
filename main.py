import time
from fetcher import get_exchange, get_ticker_prices
from detector import find_opportunities
from simulator import execute_paper_trade, get_summary
from logger import setup_log, log_trade, print_opportunity, print_trade, print_summary, print_cycle
from config import INITIAL_CAPITAL, CYCLE_INTERVAL, TOP_ROUTES

def main():
    print("=" * 50)
    print("  TRIANGULAR ARBITRAGE — PAPER TRADING")
    print(f"  Capital simulado: ${INITIAL_CAPITAL} USDT")
    print(f"  Exchange: Binance (solo lectura de precios)")
    print("=" * 50)

    setup_log()
    exchange = get_exchange()
    cycle = 0

    while True:
        cycle += 1
        try:
            prices = get_ticker_prices(exchange)
            summary = get_summary()
            capital = summary['capital_actual']

            opportunities = find_opportunities(prices, capital)
            print_cycle(cycle, len(opportunities))

            if opportunities:
                print(f"\nTop oportunidades:")
                for i, opp in enumerate(opportunities[:TOP_ROUTES]):
                    print_opportunity(opp, i + 1)

                best = opportunities[0]
                trade = execute_paper_trade(best)
                log_trade(trade)
                print_trade(trade)

            if cycle % 10 == 0:
                print_summary(get_summary())

            time.sleep(CYCLE_INTERVAL)

        except KeyboardInterrupt:
            print("\n\nDetenido por usuario.")
            print_summary(get_summary())
            break
        except Exception as e:
            print(f"Error en ciclo {cycle}: {e}")
            time.sleep(30)

if __name__ == "__main__":
    main()
