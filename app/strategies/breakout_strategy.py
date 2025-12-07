from app.strategies.base_strategy import BaseStrategy
from app.logger import LOGGER


class BreakoutStrategy(BaseStrategy):
    """
    Breakout strategy that monitors price movements and executes trades
    when price breaks above a specified limit.
    """
    
    def __init__(self, name: str, symbol: str, limit: float, size: int, check_interval: float = 1.0, stop_loss: float, **kwargs):
        """
        Initialize the breakout strategy.
        
        Args:
            name: Unique name for this strategy instance
            symbol: Trading symbol to monitor
            limit: Price limit to trigger buy order
            size: Position size in dollars
            check_interval: Time in seconds between price checks
        """
        config = {
            "symbol": symbol,
            "limit": limit,
            "size": size,
            "check_interval": check_interval,
            **kwargs
        }
        super().__init__(name, config)
        self.symbol = symbol
        self.limit = limit
        self.size = size
        self.check_interval = check_interval
        self.stop_loss = stop_loss
        self.status = "running" # 
    
    def run(self) -> None:
        """Main strategy loop that checks prices and executes trades."""
        LOGGER.info(f"BreakoutStrategy '{self.name}' started monitoring {self.symbol} with limit ${self.limit}")
        
        while not self.stop_event.is_set():
            try:
                # Get current price
                #price = self.database_controller.query_price()
                price = self.trading_controller.get_price(self.symbol)
                
                # Check if price has broken above limit
                if not order_sent and price >= self.limit:
                    LOGGER.info(f"Breakout detected! {self.symbol} at ${price} >= ${self.limit}")
                    
                    # Calculate quantity
                    quantity = round(self.size / price, 0)
                    
                    # Send order
                    order_sent = self.trading_controller.send_order(
                        symbol=self.symbol,
                        quantity=int(quantity)
                    )                    
                    LOGGER.info(f"Order placed: {quantity} shares of {self.symbol}")
                    self.stop()
                    
                elif order_sent and
                
                # Wait before next check
                self.stop_event.wait(self.check_interval)
                
            except Exception as e:
                LOGGER.error(f"Error in BreakoutStrategy '{self.name}': {e}", exc_info=True)
                # Wait a bit before retrying to avoid tight error loops
                self.stop_event.wait(self.check_interval)
        
        LOGGER.info(f"BreakoutStrategy '{self.name}' stopped")

