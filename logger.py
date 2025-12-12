from loguru import logger


logger.remove()
logger.add("logs/debug.log", rotation="2 MB", serialize=True, backtrace=True, diagnose=True, level="DEBUG")
logger.add("logs/error.log", rotation="2 MB", serialize=True, backtrace=True, diagnose=True, level="ERROR")
logger.add("logs/info.log", rotation="2 MB", serialize=True, backtrace=True, diagnose=True, level="INFO")

