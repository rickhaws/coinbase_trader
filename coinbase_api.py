# coinbase_api.py
import requests

BASE_URL = "https://api.exchange.coinbase.com"

def get_current_price(symbol="ETH-USD"):
    """Fetch the current spot price for a crypto pair."""
    url = f"{BASE_URL}/products/{symbol}/ticker"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    return float(data["price"])

if __name__ == "__main__":
    print(f"Current ETH/USD price: ${get_current_price():,.2f}")
