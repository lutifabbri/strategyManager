from dotenv import find_dotenv, load_dotenv
import os
import json
from typing import List, Dict, Any
from app.logger import LOGGER

load_dotenv(find_dotenv())

class Config:
    prop_trading_url = os.getenv("PROP_TRADING_URL")
    
    @staticmethod
    def get_initial_strategies() -> List[Dict[str, Any]]:
        """
        Get initial strategies to start on application startup.
        Can be configured via INITIAL_STRATEGIES environment variable (JSON)
        or returns default breakout strategy.
        
        Example env var format:
        INITIAL_STRATEGIES='[{"type": "breakout", "name": "breakout_AAPL", "symbol": "AAPL", "limit": 150.0, "size": 1000}]'
        """
        strategies_json = os.getenv("INITIAL_STRATEGIES")
        
        if strategies_json:
            try:
                strategies = json.loads(strategies_json)
                if isinstance(strategies, list):
                    LOGGER.info("Loaded %d initial strategies from config", len(strategies))
                    return strategies
                else:
                    LOGGER.warning("INITIAL_STRATEGIES must be a JSON array, using defaults")
            except json.JSONDecodeError as e:
                LOGGER.warning("Failed to parse INITIAL_STRATEGIES: %s, using defaults", e)
        
        # Default: return empty list (no strategies start by default)
        # Uncomment below to start a default breakout strategy:
        # return [{
        #     "type": "breakout",
        #     "name": "breakout_default",
        #     "symbol": "AAPL",
        #     "limit": 150.0,
        #     "size": 1000,
        #     "check_interval": 1.0
        # }]
        return []

config = Config()