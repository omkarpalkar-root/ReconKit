import logging

logger = logging.getLogger("ReconKit")

logger.setLevel(logging.INFO)

handler = logging.FileHandler("reconkit.log")

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

handler.setFormatter(formatter)

logger.addHandler(handler)
