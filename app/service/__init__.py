from app.service.strategy_service import StrategyService

# Global singleton instance
strategy_service = StrategyService()

__all__ = ["StrategyService", "strategy_service"]

