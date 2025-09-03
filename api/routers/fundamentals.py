from fastapi import APIRouter, Query
from fastapi_cache.decorator import cache
import yfinance as yf
from ..models.responses import AssetProfileResponse
from ..exceptions import YahooFinanceException

router = APIRouter()

@router.get("/asset-profile", response_model=AssetProfileResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_asset_profile(symbol: str = Query(..., description="Stock symbol, e.g., AAPL")):
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        
        if not info:
            raise YahooFinanceException(f"No data available for symbol: {symbol}")
            
        # Simple cleaning of the response
        cleaned_info = {}
        for key, value in info.items():
            if value is not None:
                cleaned_info[str(key)] = str(value) if not isinstance(value, (str, int, float, bool)) else value
                
        if not cleaned_info:
            raise YahooFinanceException(f"No valid profile data found for {symbol}")
            
        return {"symbol": symbol, "profile": cleaned_info}
        
    except Exception as e:
        raise YahooFinanceException(f"Failed to fetch data for {symbol}: {str(e)}")
