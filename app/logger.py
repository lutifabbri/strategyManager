import logging
from logging import LogRecord

class CustomFormatter(logging.Formatter):
    green = "\x1b[38;5;10m"
    grey = "\x1b[38;20m"
    yellow = "\x1b[33;20m"
    red = "\x1b[31;20m"
    bold_red = "\x1b[31;1m"
    reset = "\x1b[0m"

    DEFAULT_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s (%(filename)s:%(lineno)d)"

    FORMATS = {
        logging.DEBUG: grey + DEFAULT_FORMAT + reset,
        logging.INFO: green + DEFAULT_FORMAT + reset,
        logging.WARNING: yellow + DEFAULT_FORMAT + reset,
        logging.ERROR: red + DEFAULT_FORMAT + reset,        
        logging.CRITICAL: bold_red + DEFAULT_FORMAT + reset
    }

    def format(self, record: LogRecord) -> str:
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)
    
# Get the logger to format
LOGGER = logging.getLogger()
LOGGER.setLevel(logging.DEBUG)
# Create console handler with higher log level
ch = logging.StreamHandler()
ch.setFormatter(CustomFormatter())
LOGGER.addHandler(ch)
