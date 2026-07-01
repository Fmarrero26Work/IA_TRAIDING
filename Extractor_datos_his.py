import ccxt
import pandas as pd
from datetime import datetime

def extraer_datos_historicos(symbol='BTC/USDT', timeframe='1h', limit=100):
    # Inicializar el exchange (Binance como ejemplo)
    exchange = ccxt.binance({
        'enableRateLimit': True, # Crucial para no ser bloqueado por la API
    })

    print(f"Extrayendo {limit} velas de {timeframe} para {symbol}...")
    
    # Obtener datos OHLCV
    velas = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
    
    # Convertir a DataFrame de Pandas para manipulación matricial
    df = pd.DataFrame(velas, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    
    # Formatear el timestamp (milisegundos a Datetime legible)
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    
    return df

if __name__ == "__main__":
    datos_mercado = extraer_datos_historicos()
    print(datos_mercado.head())
    print(f"\nTotal de registros extraídos: {len(datos_mercado)}")