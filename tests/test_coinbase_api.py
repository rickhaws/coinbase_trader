from coinbase_api import get_current_price

def test_get_current_price_returns_float():
    """Ensure we get a numeric price value from Coinbase."""
    price = get_current_price("ETH-USD")
    assert isinstance(price, float)
    assert price > 0
    