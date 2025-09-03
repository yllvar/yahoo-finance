from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from .exceptions import YahooFinanceException
from .routers import market_data, fundamentals, financials, quotes

# Caching imports
from fastapi_cache import FastAPICache
from fastapi_cache.backends.inmemory import InMemoryBackend

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize cache
    FastAPICache.init(InMemoryBackend(), prefix="fastapi-cache")
    yield
    # Shutdown: (not needed for in-memory)

app = FastAPI(
    title="Yahoo Finance API",
    description="An unofficial API for Yahoo Finance data, ready for RapidAPI.",
    version="1.0.0",
    lifespan=lifespan
)

@app.exception_handler(YahooFinanceException)
async def yahoo_finance_exception_handler(request: Request, exc: YahooFinanceException):
    return JSONResponse(
        status_code=500,
        content={"message": f"An error occurred: {exc.message}"},
    )

# Health check endpoint
@app.get("/")
def read_root():
    return {"status": "ok", "message": "Welcome to the Yahoo Finance API"}

# Include the routers for different data categories
app.include_router(market_data.router, prefix="/market", tags=["Market Data"])
app.include_router(fundamentals.router, prefix="/fundamentals", tags=["Fundamentals"])
app.include_router(financials.router, prefix="/financials", tags=["Financials"])
app.include_router(quotes.router, prefix="/quotes", tags=["Quotes"])
