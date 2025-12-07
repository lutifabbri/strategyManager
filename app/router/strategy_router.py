from fastapi import APIRouter
from app.service import strategy_service
from app.utils import create_error_response, encode_json_response
from app.models.strategy_model import BreakoutStrategyModel
from typing import Optional


router = APIRouter(
    tags = ["strategy"],
    prefix = "/api/v1/strategy",
)

@router.get("/")
async def get_strategy(name: Optional[str] = None):
    """Get strategy information. If name is provided, returns that strategy, otherwise returns all."""
    strategy = strategy_service.get_strategy(name)
    return encode_json_response(data=strategy)


@router.post("/run")
async def add_breakout_strategy(strategy_data: BreakoutStrategyModel):
    """Add and start a new breakout strategy."""
    try:
        # NOTE: Check that strsategy exists
        config = strategy_data.model_dump()
        strategy = strategy_service.add_and_start_strategy(config)
        return encode_json_response(data=strategy.get_status())
    except Exception as e:
        return create_error_response(message=str(e))

@router.delete("/{strategy_name}")
async def remove_strategy(strategy_name: str):
    """Stop and remove a strategy."""
    try:
        success = strategy_service.remove_strategy(strategy_name)
        if success:
            return encode_json_response(data={"message": f"Strategy '{strategy_name}' removed successfully"})
        else:
            return create_error_response(message=f"Strategy '{strategy_name}' not found", status_code=404)
    except Exception as e:
        return create_error_response(message=str(e))