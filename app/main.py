from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.logger import LOGGER
from app.router import strategy_router
from app.service import strategy_service
from app.config import config
import sys
from signal import signal, SIGINT
from typing import Any

def signal_handler(_sig: Any, _frame: Any) -> None:
    LOGGER.info("Received termination signal. Shutting down...")
    sys.exit(0)

signal(SIGINT, signal_handler)

@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Startup code here
    LOGGER.info("Starting FastAPI application for strategy manager.")
    
    # Start initial strategies
    initial_strategies = config.get_initial_strategies()
    strategy_service.start_all(initial_strategies)
    
    yield
    
    # Shutdown code here
    LOGGER.info("Shutting down the FastAPI application.")
    # Stop all strategies gracefully
    strategy_service.stop_all()

app = FastAPI(lifespan=lifespan)

# Include all routers organized by category
app.include_router(strategy_router.router)      # Strategy-related endpoints