# Yahoo Finance API

A FastAPI-based wrapper around the Yahoo Finance API, providing clean and structured financial data endpoints.

## Features

- **Market Data**: Historical prices, market quotes, and trading information
- **Fundamentals**: Company profiles, financial statements, and key metrics
- **Caching**: Built-in response caching for better performance
- **Rate Limiting**: Protection against API rate limits
- **RESTful API**: Standardized API responses in JSON format

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/yahoo-finance-api.git
   cd yahoo-finance
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the server:
   ```bash
   uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. Access the API documentation at: http://localhost:8000/docs

## Available Endpoints

### Market Data
- `GET /market/quote?symbol=AAPL` - Get current market quote
- `GET /market/historical-prices?symbol=AAPL&start_date=2023-01-01&end_date=2023-12-31` - Get historical prices

### Fundamentals
- `GET /fundamentals/asset-profile?symbol=AAPL` - Get company profile and key information
- `GET /financials/balance-sheet/annual?symbol=AAPL` - Get annual balance sheet
- `GET /financials/income-statement/quarterly?symbol=AAPL` - Get quarterly income statement
- `GET /financials/cash-flow/annual?symbol=AAPL` - Get annual cash flow statement

## Configuration

Environment variables can be set in a `.env` file:

```env
# Server configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# Cache settings (in seconds)
CACHE_EXPIRE=3600
```

## Development

### Running Tests
```bash
pytest
```

### Code Formatting
```bash
black .
```

### Linting
```bash
flake8
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Data provided by [Yahoo Finance](https://finance.yahoo.com/)
- Uses [yfinance](https://pypi.org/project/yfinance/) for data fetching
