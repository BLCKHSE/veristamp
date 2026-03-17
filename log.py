import logging
from logging.handlers import TimedRotatingFileHandler
from os import makedirs

from settings import get_settings

Settings = get_settings()

makedirs(Settings.LOG_DIR, exist_ok=True)

rotating_handler: TimedRotatingFileHandler = TimedRotatingFileHandler(
    f'{Settings.LOG_DIR}/veristamp.log',
    when='midnight', # Rotate at midnight
    interval=1, # Every 1 day
    backupCount=7 # Keep last 7 days
)
rotating_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))

error_level = logging.DEBUG
if Settings.ENVIRONMENT == 'TESTING':
    error_level = logging.ERROR
elif Settings.ENVIRONMENT == 'PRODUCTION':
    error_level = logging.INFO

logger = logging.getLogger(__name__)
rotating_handler.setLevel(error_level)
logging.basicConfig(level=error_level,handlers=[rotating_handler])
