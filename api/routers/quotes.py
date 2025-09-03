import json
from fastapi import APIRouter, Query
from fastapi_cache.decorator import cache
import yfinance as yf
from typing import List
from ..models.responses import QuoteResponse
from ..exceptions import YahooFinanceException

router = APIRouter()

@router.get("", response_model=QuoteResponse)
@cache(expire=300)  # Cache for 5 minutes
def get_quotes(symbols: List[str] = Query(..., description="List of stock symbols, e.g., AAPL,MSFT")):
    quotes = {}
    try:
        for symbol in symbols:
            ticker = yf.Ticker(symbol)
            # Convert the lazy-loading dict to a standard dict to pass Pydantic validation
            quotes[symbol] = {k: v for k, v in ticker.fast_info.items()}
    except Exception as e:
        raise YahooFinanceException(message=str(e))

    return {"quotes": quotes}
