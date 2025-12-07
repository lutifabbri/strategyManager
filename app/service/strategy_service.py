from typing import Dict, List, Optional
from app.strategies.base_strategy import BaseStrategy
from app.strategies.breakout_strategy import BreakoutStrategy
from app.logger import LOGGER


class StrategyService:
    """
    Strategy Manager that manages all running strategies.
    Each strategy runs in its own process.
    """
    
    def __init__(self):
        self.strategies: Dict[str, BaseStrategy] = {}
    
    def start_all(self, initial_strategies: List[Dict] = None) -> None:
        """
        Start all initial strategies.
        
        Args:
            initial_strategies: List of strategy configurations to start
        """
        if not initial_strategies:
            LOGGER.info("No initial strategies configured")
            return
        
        for strategy_config in initial_strategies:
            try:
                self.add_and_start_strategy(strategy_config)
            except (ValueError, KeyError) as e:
                LOGGER.error("Failed to start strategy %s: %s", strategy_config.get('name', 'unknown'), e, exc_info=True)
    
    def add_and_start_strategy(self, config: Dict) -> BaseStrategy:
        """
        Create and start a new strategy.
        
        Args:
            config: Strategy configuration dictionary with at least 'type' and 'name' keys
            
        Returns:
            The created and started strategy instance
        """
        strategy_type = config.get("type")
        strategy_name = config.get("name")
        
        if not strategy_name:
            raise ValueError("Strategy config must include 'name'")
        
        if strategy_name in self.strategies:
            raise ValueError("Strategy with name '%s' already exists" % strategy_name)
        
        # Create strategy instance based on type
        if strategy_type == "breakout":
            strategy = BreakoutStrategy(
                name=strategy_name,
                symbol=config.get("symbol"),
                limit=config.get("limit"),
                size=config.get("size"),
                check_interval=config.get("check_interval", 1.0)
            )
        else:
            raise ValueError("Unknown strategy type: %s" % strategy_type)
        
        # Start the strategy
        strategy.start()
        self.strategies[strategy_name] = strategy
        LOGGER.info("Added and started strategy: %s", strategy_name)
        
        return strategy
    
    def remove_strategy(self, name: str) -> bool:
        """
        Stop and remove a strategy.
        
        Args:
            name: Name of the strategy to remove
            
        Returns:
            True if strategy was removed, False if not found
        """
        if name not in self.strategies:
            LOGGER.warning("Strategy '%s' not found", name)
            return False
        
        strategy = self.strategies[name]
        strategy.stop()
        del self.strategies[name]
        LOGGER.info("Removed strategy: %s", name)
        return True
    
    def get_strategy(self, name: str = None) -> Optional[BaseStrategy | List[Dict]]:
        """
        Get strategy information.
        
        Args:
            name: Optional strategy name. If None, returns all strategies
            
        Returns:
            Strategy status dict or list of all strategy statuses
        """
        if name:
            strategy = self.strategies.get(name)
            return strategy.get_status() if strategy else None
        
        return [strategy.get_status() for strategy in self.strategies.values()]
    
    def stop_all(self) -> None:
        """Stop all running strategies."""
        LOGGER.info("Stopping %d strategies...", len(self.strategies))
        for name, strategy in list(self.strategies.items()):
            try:
                strategy.stop()
            except Exception as e:
                LOGGER.error("Error stopping strategy %s: %s", name, e, exc_info=True)
        self.strategies.clear()
        LOGGER.info("All strategies stopped")
