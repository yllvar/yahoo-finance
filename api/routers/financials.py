from fastapi import APIRouter, Query
from fastapi_cache.decorator import cache
import yfinance as yf
from ..models.responses import BalanceSheetResponse, IncomeStatementResponse, CashFlowResponse
from ..exceptions import YahooFinanceException

router = APIRouter()

@router.get("/balance-sheet/annual", response_model=BalanceSheetResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_annual_balance_sheet(symbol: str = Query(..., description="Stock symbol, e.g., AAPL")):
    try:
        ticker = yf.Ticker(symbol)
        # Add a small delay to avoid rate limiting
        import time; time.sleep(1)
        df = ticker.balance_sheet
        if df.empty:
            # Try alternative method if the first one returns empty
            df = ticker.get_balance_sheet()
    except Exception as e:
        import logging
        logging.error(f"Error fetching balance sheet for {symbol}: {str(e)}")
        raise YahooFinanceException(message=f"Failed to fetch balance sheet: {str(e)}")

    if df.empty:
        return {"symbol": symbol, "data": []}

    df.columns = df.columns.astype(str)
    df.reset_index(inplace=True)
    df = df.rename(columns={'index': 'metric'})
    
    # Convert DataFrame to the list of dictionaries format expected by the model
    data_dict = df.to_dict(orient='records')
    
    return {"symbol": symbol, "data": data_dict}

@router.get("/balance-sheet/quarterly", response_model=BalanceSheetResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_quarterly_balance_sheet(symbol: str = Query(..., description="Stock symbol, e.g., AAPL")):
    try:
        ticker = yf.Ticker(symbol)
        import time; time.sleep(1)  # Rate limiting
        df = ticker.quarterly_balance_sheet
        if df.empty:
            df = ticker.get_balance_sheet(freq='quarterly')
    except Exception as e:
        import logging
        logging.error(f"Error fetching quarterly balance sheet for {symbol}: {str(e)}")
        raise YahooFinanceException(message=f"Failed to fetch quarterly balance sheet: {str(e)}")

    if df.empty:
        return {"symbol": symbol, "data": []}

    df.columns = df.columns.astype(str)
    df.reset_index(inplace=True)
    df = df.rename(columns={'index': 'metric'})
    data_dict = df.to_dict(orient='records')
    return {"symbol": symbol, "data": data_dict}

@router.get("/income-statement/annual", response_model=IncomeStatementResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_annual_income_statement(symbol: str = Query(..., description="Stock symbol, e.g., AAPL")):
    try:
        ticker = yf.Ticker(symbol)
        import time; time.sleep(1)  # Rate limiting
        df = ticker.income_stmt
        if df.empty:
            df = ticker.get_income_stmt()
    except Exception as e:
        import logging
        logging.error(f"Error fetching income statement for {symbol}: {str(e)}")
        raise YahooFinanceException(message=f"Failed to fetch income statement: {str(e)}")

    if df.empty:
        return {"symbol": symbol, "data": []}

    df.columns = df.columns.astype(str)
    df.reset_index(inplace=True)
    df = df.rename(columns={'index': 'metric'})
    data_dict = df.to_dict(orient='records')
    return {"symbol": symbol, "data": data_dict}

@router.get("/income-statement/quarterly", response_model=IncomeStatementResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_quarterly_income_statement(symbol: str = Query(..., description="Stock symbol, e.g., AAPL")):
    try:
        ticker = yf.Ticker(symbol)
        import time; time.sleep(1)  # Rate limiting
        df = ticker.quarterly_income_stmt
        if df.empty:
            df = ticker.get_income_stmt(freq='quarterly')
    except Exception as e:
        import logging
        logging.error(f"Error fetching quarterly income statement for {symbol}: {str(e)}")
        raise YahooFinanceException(message=f"Failed to fetch quarterly income statement: {str(e)}")

    if df.empty:
        return {"symbol": symbol, "data": []}

    df.columns = df.columns.astype(str)
    df.reset_index(inplace=True)
    df = df.rename(columns={'index': 'metric'})
    data_dict = df.to_dict(orient='records')
    return {"symbol": symbol, "data": data_dict}

@router.get("/cash-flow/annual", response_model=CashFlowResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_annual_cash_flow(symbol: str = Query(..., description="Stock symbol, e.g., AAPL")):
    try:
        ticker = yf.Ticker(symbol)
        import time; time.sleep(1)  # Rate limiting
        df = ticker.cashflow
        if df.empty:
            df = ticker.get_cash_flow()
    except Exception as e:
        import logging
        logging.error(f"Error fetching cash flow for {symbol}: {str(e)}")
        raise YahooFinanceException(message=f"Failed to fetch cash flow: {str(e)}")

    if df.empty:
        return {"symbol": symbol, "data": []}

    df.columns = df.columns.astype(str)
    df.reset_index(inplace=True)
    df = df.rename(columns={'index': 'metric'})
    data_dict = df.to_dict(orient='records')
    return {"symbol": symbol, "data": data_dict}

@router.get("/cash-flow/quarterly", response_model=CashFlowResponse)
@cache(expire=3600)  # Cache for 1 hour
def get_quarterly_cash_flow(symbol: str = Query(..., description="Stock symbol, e.g., AAPL")):
    try:
        ticker = yf.Ticker(symbol)
        import time; time.sleep(1)  # Rate limiting
        df = ticker.quarterly_cashflow
        if df.empty:
            df = ticker.get_cash_flow(freq='quarterly')
    except Exception as e:
        import logging
        logging.error(f"Error fetching quarterly cash flow for {symbol}: {str(e)}")
        raise YahooFinanceException(message=f"Failed to fetch quarterly cash flow: {str(e)}")

    if df.empty:
        return {"symbol": symbol, "data": []}

    df.columns = df.columns.astype(str)
    df.reset_index(inplace=True)
    df = df.rename(columns={'index': 'metric'})
    data_dict = df.to_dict(orient='records')
    return {"symbol": symbol, "data": data_dict}
