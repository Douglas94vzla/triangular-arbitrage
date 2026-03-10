# Triangular Arbitrage — Paper Trading Bot

Bot de arbitraje triangular en crypto con simulación de capital real.
Detecta rutas USDT → CoinA → CoinB → USDT con profit positivo usando precios en vivo de Binance.

## Stack
- Python 3.12
- ccxt (conexión a exchanges)
- Paper trading (sin dinero real)

## Instalación
```bash
git clone https://github.com/TU_USUARIO/triangular-arbitrage.git
cd triangular-arbitrage
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Cómo funciona
1. Cada 10 segundos obtiene precios de todos los pares en Binance
2. Calcula todas las rutas triangulares posibles
3. Filtra las que tienen profit mayor a 0.3% después de fees
4. Simula el trade con el capital actual
5. Guarda historial en data/paper_trades.json y logs/arbitrage_log.csv

## Configuración
Edita config.py para ajustar capital, monedas, frecuencia y profit mínimo.
