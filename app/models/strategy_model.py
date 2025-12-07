from pydantic import BaseModel, Field
from typing import Optional


class BaseStrategyModel(BaseModel):
    """Base model for all strategy request models."""
    name: str = Field(..., description="Unique name for this strategy instance")
    type: str = Field(..., description="Type of strategy")


class BreakoutStrategyModel(BaseStrategyModel):
    """Model for breakout strategy creation request."""
    symbol: str = Field(..., description="Trading symbol to monitor")
    limit: float = Field(..., description="Price limit to trigger buy order")
    size: int = Field(..., description="Position size in dollars")
    check_interval: float = Field(default=1.0, description="Time in seconds between price checks")
    type: str = Field(default="breakout", description="Type of strategy")

