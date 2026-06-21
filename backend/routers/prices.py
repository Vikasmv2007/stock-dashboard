from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from schemas import PriceResponse
from price_service import fetch_stock_price, fetch_crypto_price

router = APIRouter(prefix="/prices", tags=["prices"])


@router.get("/{symbol}", response_model=PriceResponse)
def get_price(symbol: str, asset_type: str = "stock", db: Session = Depends(get_db)):
    """
    Get current price for a stock or crypto.
    
    Example:
    - /prices/AAPL?asset_type=stock
    - /prices/BTC?asset_type=crypto
    """
    if asset_type == "stock":
        result = fetch_stock_price(symbol.upper())
    elif asset_type == "crypto":
        result = fetch_crypto_price(symbol.upper())
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="asset_type must be 'stock' or 'crypto'"
        )
    
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=result["error"]
        )
    
    return result


@router.get("/history/{symbol}")
def get_price_history(symbol: str, limit: int = 100, db: Session = Depends(get_db)):
    """Get price history for charting"""
    from models import PriceHistory
    
    history = db.query(PriceHistory).filter(
        PriceHistory.symbol == symbol.upper()
    ).order_by(PriceHistory.recorded_at.desc()).limit(limit).all()
    
    if not history:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No price history found"
        )
    
    return [
        {
            "price": h.price,
            "change_pct": h.change_pct,
            "recorded_at": h.recorded_at
        }
        for h in reversed(history)
    ]