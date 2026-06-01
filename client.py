import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import setup_logger

# Load keys from your .env file
load_dotenv()

logger = setup_logger()

def get_client() -> Client:
    """
    Creates and returns a Binance client connected to the TESTNET.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    secret_key = os.getenv("BINANCE_SECRET_KEY")

    # Make sure keys are not empty
    if not api_key or not secret_key:
        logger.error("API keys not found! Please check your .env file.")
        raise ValueError("Missing API keys. Add them to your .env file.")

    logger.info("Connecting to Binance Futures Testnet...")

    # testnet=True tells the library to use testnet URLs automatically
    client = Client(
        api_key=api_key,
        api_secret=secret_key,
        testnet=True
    )

    logger.info("Successfully connected to Binance Futures Testnet.")
    return client