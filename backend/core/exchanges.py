import ccxt
def fetch_ticker(exchange_id="binance",symbol="BTC/USDT"):
    # Public market data only; this adapter deliberately exposes no private trading methods.
    if not hasattr(ccxt,exchange_id): raise ValueError("Unsupported exchange.")
    exchange=getattr(ccxt,exchange_id)({"enableRateLimit":True,"timeout":10000})
    if not exchange.has.get("fetchTicker"): raise ValueError("Exchange does not support ticker retrieval.")
    ticker=exchange.fetch_ticker(symbol)
    return {k:ticker.get(k) for k in ("symbol","last","bid","ask","high","low","percentage","baseVolume","quoteVolume","datetime")}
