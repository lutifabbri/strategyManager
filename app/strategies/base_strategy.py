from abc import ABC, abstractmethod
from multiprocessing import Process, Event
from typing import Dict, Any
from app.logger import LOGGER
from app.controller.prop_trading_controller import prop_trading_controller
from app.controller.database_controller import database_controller


class BaseStrategy(ABC):
    """
    Abstract base class for all trading strategies.
    Each strategy runs in its own process and implements the run loop.
    """
    
    def __init__(self, name: str, config: Dict[str, Any] = None):
        """
        Initialize the strategy.
        
        Args:
            name: Unique name for this strategy instance
            config: Configuration dictionary for the strategy
        """
        self.name = name
        self.trading_controller = prop_trading_controller
        self.database_controller = database_controller
        self.config = config or {}
        self.process: Process | None = None
        self.stop_event = Event()
        self.is_running = False
        
    @abstractmethod
    def run(self) -> None:
        """
        Main strategy execution loop.
        This method should run until stop_event is set.
        """
        pass
    
    def start(self) -> None:
        """Start the strategy in a separate process."""
        if self.is_running:
            LOGGER.warning(f"Strategy {self.name} is already running")
            return
            
        self.stop_event.clear()
        self.process = Process(target=self._run_wrapper, name=f"Strategy-{self.name}")
        self.process.start()
        self.is_running = True
        LOGGER.info(f"Started strategy: {self.name} (PID: {self.process.pid})")
    
    def stop(self, timeout: float = 5.0) -> None:
        """
        Stop the strategy gracefully.
        
        Args:
            timeout: Maximum time to wait for process to terminate
        """
        if not self.is_running or self.process is None:
            return
            
        LOGGER.info(f"Stopping strategy: {self.name}")
        self.stop_event.set()
        
        if self.process.is_alive():
            self.process.join(timeout=timeout)
            if self.process.is_alive():
                LOGGER.warning(f"Strategy {self.name} did not stop gracefully, terminating...")
                self.process.terminate()
                self.process.join()
        
        self.is_running = False
        LOGGER.info(f"Stopped strategy: {self.name}")
    
    def _run_wrapper(self) -> None:
        """Wrapper that handles exceptions and logging for the strategy run loop."""
        try:
            LOGGER.info(f"Strategy {self.name} process started")
            self.run()
        except Exception as e:
            LOGGER.error(f"Strategy {self.name} encountered an error: {e}", exc_info=True)
        finally:
            LOGGER.info(f"Strategy {self.name} process ended")
    
    def get_status(self) -> Dict[str, Any]:
        """Get the current status of the strategy."""
        return {
            "name": self.name,
            "is_running": self.is_running,
            "pid": self.process.pid if self.process and self.process.is_alive() else None,
            "config": self.config
        }

