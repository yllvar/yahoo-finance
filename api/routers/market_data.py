from fastapi import APIRouter, Query
from fastapi_cache.decorator import cache
from fastapi.responses import Response
import yfinance as yf
from ..models.responses import HistoricalPricesResponse
from ..exceptions import YahooFinanceException

router = APIRouter()

@router.get("/historical-prices", response_model=HistoricalPricesResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_historical_prices(
    symbol: str = Query(..., description="Stock symbol, e.g., AAPL"),
    start_date: str = Query(..., description="Start date in YYYY-MM-DD format"),
    end_date: str = Query(..., description="End date in YYYY-MM-DD format"),
    frequency: str = Query("1d", description="Data frequency: 1d, 1wk, 1mo"),
    data_format: str = Query("json", description="Output format: json or csv"),
):
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(start=start_date, end=end_date, interval=frequency)
    except Exception as e:
        raise YahooFinanceException(message=str(e))

    if df.empty:
        return {"symbol": symbol, "prices": []}

    if data_format.lower() == "csv":
        return Response(content=df.to_csv(), media_type="text/csv")

    # Rename column to match the Pydantic model and convert to dict
    df = df.reset_index()
    df = df.rename(columns={'Stock Splits': 'Stock_Splits'})
    prices = df.to_dict('records')
    
    return {"symbol": symbol, "data": prices}
