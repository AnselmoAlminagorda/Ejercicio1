import MetaTrader5 as mt5
import pandas as pd

mt5.initialize()

symbols = ["EURUSDm", "XAUUSDm"]

for symbol in symbols:
    # Comprobar si existe el símbolo
    info = mt5.symbol_info(symbol)
    if info is None:
        print(f"⚠️ El símbolo {symbol} no existe en este broker.")
        continue

    # Descargar 200 velas H1
    rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_H1, 0, 200)

    if rates is None or len(rates) == 0:
        print(f"⚠️ No hay datos para {symbol}. Verifica que esté en la Observación del Mercado.")
        continue

    # Convertir a DataFrame
    df = pd.DataFrame(rates)
    df['time'] = pd.to_datetime(df['time'], unit='s')

    # Guardar en CSV
    df.to_csv(f"{symbol}_H1.csv", index=False)
    print(f"✅ {symbol} -> {len(df)} velas guardadas en {symbol}_H1.csv")
