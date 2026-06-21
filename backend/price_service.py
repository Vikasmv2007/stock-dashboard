import httpx
import json
from datetime import datetime
from cache import get_cached, set_cache
from config import settings
from sqlalchemy.orm import Session
from models import PriceHistory

# Alpha Vantage for stocks
ALPHA_VANTAGE_URL = "https://www.alphavantage.co/query"

# CoinGecko for crypto (free, no key needed)
COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price"


def fetch_stock_price(symbol: str) -> dict:
    """Fetch stock price from Alpha Vantage"""
    cache_key = f"stock:{symbol}"
    
    # Check cache first
    cached = get_cached(cache_key)
    if cached:
        return json.loads(cached)
    
    # Not cached, fetch from API
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": settings.ALPHA_VANTAGE_API_KEY
    }
    
    try:
        response = httpx.get(ALPHA_VANTAGE_URL, params=params, timeout=10)
        data = response.json()
        
        if "Global Quote" not in data or not data["Global Quote"]:
            return {"error": "Symbol not found"}
        
        quote = data["Global Quote"]
        price_data = {
            "symbol": symbol,
            "price": float(quote.get("05. price", 0)),
            "change_pct": float(quote.get("10. change percent", "0").rstrip("%")),
            "volume": int(quote.get("06. volume", 0))
        }
        
        # Cache for 15 seconds
        set_cache(cache_key, json.dumps(price_data), ttl=15)
        return price_data
    
    except Exception as e:
        return {"error": str(e)}


def fetch_crypto_price(symbol: str) -> dict:
    """Fetch crypto price from CoinGecko"""
    cache_key = f"crypto:{symbol}"
    
    # Check cache first
    cached = get_cached(cache_key)
    if cached:
        return json.loads(cached)
    
    # Map symbol to CoinGecko ID
    symbol_map = {
        "BTC": "bitcoin",
        "ETH": "ethereum",
        "BNB": "binancecoin",
        "XRP": "ripple",
        "ADA": "cardano",
        "SOL": "solana",
        "DOGE": "dogecoin",
        "USDT": "tether",
    }
    
    coin_id = symbol_map.get(symbol.upper())
    if not coin_id:
        return {"error": f"Crypto symbol {symbol} not supported"}
    
    params = {
        "ids": coin_id,
        "vs_currencies": "usd",
        "include_market_cap": "false",
        "include_24hr_vol": "true",
        "include_24hr_change": "true"
    }
    
    try:
        response = httpx.get(COINGECKO_URL, params=params, timeout=10)
        data = response.json()
        
        if coin_id not in data:
            return {"error": "Crypto not found"}
        
        crypto_data = data[coin_id]
        price_data = {
            "symbol": symbol,
            "price": float(crypto_data.get("usd", 0)),
            "change_pct": float(crypto_data.get("usd_24h_change", 0)),
            "volume": int(crypto_data.get("usd_24h_vol", 0)) if crypto_data.get("usd_24h_vol") else None
        }
        
        # Cache for 15 seconds
        set_cache(cache_key, json.dumps(price_data), ttl=15)
        return price_data
    
    except Exception as e:
        return {"error": str(e)}


def save_price_history(db: Session, symbol: str, price: float, change_pct: float = None, volume: int = None):
    """Save price to history table"""
    history = PriceHistory(
        symbol=symbol,
        price=price,
        change_pct=change_pct,
        volume=volume,
        recorded_at=datetime.utcnow()
    )
    db.add(history)
    db.commit()
