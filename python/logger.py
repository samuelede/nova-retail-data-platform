import logging

# Single logging config for the whole pipeline.
# All modules do: from python.logger import logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger("nova_retail")
