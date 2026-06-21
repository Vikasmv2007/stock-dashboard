from apscheduler.schedulers.background import BackgroundScheduler
from price_service import fetch_stock_price, fetch_crypto_price
from websocket_manager import manager

scheduler = BackgroundScheduler()

SYMBOLS_TO_POLL = [
    ("AAPL", "stock"),
    ("GOOGL", "stock"),
    ("BTC", "crypto"),
    ("ETH", "crypto"),
]

def poll_prices():
    prices = {}
    
    for symbol, asset_type in SYMBOLS_TO_POLL:
        if asset_type == "stock":
            result = fetch_stock_price(symbol)
        else:
            result = fetch_crypto_price(symbol)
        
        if "error" not in result:
            prices[symbol] = result
    
    if prices and manager.active_connections:
        message = {"type": "price_update", "data": prices}
        dead_connections = []
        for connection in manager.active_connections:
            try:
                import asyncio
                loop = asyncio.new_event_loop()
                loop.run_until_complete(connection.send_json(message))
                loop.close()
            except:
                dead_connections.append(connection)
        
        for conn in dead_connections:
            manager.active_connections.discard(conn)

def start_scheduler():
    if not scheduler.running:
        scheduler.add_job(poll_prices, "interval", seconds=15)
        scheduler.start()