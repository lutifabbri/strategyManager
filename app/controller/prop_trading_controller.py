from app.config import config
import requests

class PropTradingController:
    def __init__(self):
        self.url = config.prop_trading_url

    def get_price(self, symbol: str):
        url = f"{self.url}/api/v1/marketData"
        params = {
            "symbol": symbol
        }
        response = requests.get(url, params=params)
        return response.json()

    def send_order(self, symbol:str, quantity: int):
        url = f"{self.url}/api/v1/order/placeOrder"
        data = {
            "symbol": symbol,
            "qty": quantity,
            "side": "BUY"
        }
        response = requests.post(url=url, json=data)

# Module-level singleton instance
prop_trading_controller = PropTradingController()
