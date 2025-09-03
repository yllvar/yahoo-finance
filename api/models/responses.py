from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

class HistoricalPriceData(BaseModel):
    Date: datetime
    Open: float
    High: float
    Low: float
    Close: float
    Volume: int
    Dividends: float
    Stock_Splits: float

    class Config:
        # This is to handle the 'Stock Splits' key from yfinance which has a space
        # Pydantic v2 uses validation_alias
        validation_alias = {'Stock Splits': 'Stock_Splits'}
        # For Pydantic v1, you would use an alias generator

class HistoricalPricesResponse(BaseModel):
    symbol: str
    data: List[HistoricalPriceData]

class AssetProfileResponse(BaseModel):
    symbol: str
    profile: dict

class BalanceSheetResponse(BaseModel):
    symbol: str
    data: List[Dict[str, Any]]

class IncomeStatementResponse(BaseModel):
    symbol: str
    data: List[Dict[str, Any]]

class CashFlowResponse(BaseModel):
    symbol: str
    data: List[Dict[str, Any]]

class QuoteResponse(BaseModel):
    quotes: Dict[str, Dict[str, Any]]
