import requests
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

API_KEY = "d6jsg71r01qkvh5r6l4gd6jsg71r01qkvh5r6l50"
BASE_URL = "https://finnhub.io/api/v1"

class StockDataFetcher:
    def __init__(self, api_key):
        self.api_key = api_key
        self.scheduler = BackgroundScheduler()
    
    def fetch_stock_data(self, symbol):
        """Fetch stock quote"""
        try:
            endpoint = f"{BASE_URL}/quote"
            params = {"symbol": symbol, "token": self.api_key}
            response = requests.get(endpoint, params=params, timeout=10)
            data = response.json()
            
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            print(f"[{timestamp}] {symbol}: ${data.get('c')} | Change: {data.get('d')}")
            
            return data
        except Exception as e:
            print(f"Error fetching {symbol}: {e}")
            return None
    
    def start_scheduler(self, symbols, interval_minutes=1):
        """Start background scheduler"""
        # Schedule job every N minutes
        self.scheduler.add_job(
            self.fetch_multiple,
            'interval',
            minutes=interval_minutes,
            args=[symbols],
            id='stock_fetcher'
        )
        
        self.scheduler.start()
        print(f"Scheduler started. Fetching {symbols} every {interval_minutes} minutes.")
        print("Press Ctrl+C to stop.")
        
        try:
            while True:
                pass  # Keep the script running
        except KeyboardInterrupt:
            self.scheduler.shutdown()
            print("Scheduler stopped.")
    
    def fetch_multiple(self, symbols):
        """Fetch data for multiple symbols"""
        for symbol in symbols:
            self.fetch_stock_data(symbol)

if __name__ == "__main__":
    fetcher = StockDataFetcher(API_KEY)
    symbols = ["AAPL", "GOOGL", "MSFT", "TSLA"]
    
    # Fetch every 5 minutes
    fetcher.start_scheduler(symbols, interval_minutes=1)