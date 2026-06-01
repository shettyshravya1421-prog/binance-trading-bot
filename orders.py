from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(
    client: Client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
) -> dict:
    """
    Places a futures order on Binance Testnet.
    Returns the order response as a dictionary.
    """

    symbol = symbol.upper().strip()
    side = side.upper().strip()
    order_type = order_type.upper().strip()

    # Build the request summary for display
    print("\n" + "="*55)
    print("          📋 ORDER REQUEST SUMMARY")
    print("="*55)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Order Type : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("="*55 + "\n")

    logger.info(f"Placing order -> Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}, Price: {price}")

    try:
        # ---- MARKET ORDER ----
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        # ---- LIMIT ORDER ----
        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=str(price),          # Must be a string for Binance API
                timeInForce="GTC"          # GTC = Good Till Cancelled
            )

        else:
            raise ValueError(f"Unsupported order type: {order_type}")

        # Log full response
        logger.info(f"Order Response: {response}")

        # Display results nicely
        print("="*55)
        print("          ✅ ORDER PLACED SUCCESSFULLY!")
        print("="*55)
        print(f"  Order ID     : {response.get('orderId', 'N/A')}")
        print(f"  Status       : {response.get('status', 'N/A')}")
        print(f"  Symbol       : {response.get('symbol', 'N/A')}")
        print(f"  Side         : {response.get('side', 'N/A')}")
        print(f"  Type         : {response.get('type', 'N/A')}")
        print(f"  Orig Qty     : {response.get('origQty', 'N/A')}")
        print(f"  Executed Qty : {response.get('executedQty', 'N/A')}")
        avg_price = response.get('avgPrice', '0')
        if avg_price and float(avg_price) > 0:
            print(f"  Avg Price    : {avg_price}")
        print("="*55 + "\n")

        return response

    except BinanceAPIException as e:
        # Binance gave us an error (e.g., invalid symbol, insufficient balance)
        logger.error(f"Binance API Error: Code={e.status_code}, Message={e.message}")
        print(f"\n❌ Binance API Error: {e.message} (Code: {e.status_code})")
        raise

    except BinanceOrderException as e:
        # Order-specific error
        logger.error(f"Order Error: Code={e.status_code}, Message={e.message}")
        print(f"\n❌ Order Error: {e.message}")
        raise

    except Exception as e:
        # Any other unexpected error (network issues, etc.)
        logger.error(f"Unexpected error while placing order: {str(e)}")
        print(f"\n❌ Unexpected Error: {str(e)}")
        raise