from bot.logging_config import setup_logger

logger = setup_logger()

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Validates all user inputs. Raises ValueError if anything is wrong.
    """
    errors = []

    # 1. Check symbol (must be a non-empty string like BTCUSDT)
    if not symbol or not isinstance(symbol, str):
        errors.append("Symbol must be a non-empty string (e.g., BTCUSDT).")
    else:
        symbol = symbol.upper().strip()
        if len(symbol) < 3:
            errors.append(f"Symbol '{symbol}' looks too short. Example: BTCUSDT")

    # 2. Check side
    side = side.upper().strip()
    if side not in VALID_SIDES:
        errors.append(f"Side must be BUY or SELL. You entered: '{side}'")

    # 3. Check order type
    order_type = order_type.upper().strip()
    if order_type not in VALID_ORDER_TYPES:
        errors.append(f"Order type must be MARKET or LIMIT. You entered: '{order_type}'")

    # 4. Check quantity (must be a positive number)
    if quantity is None or quantity <= 0:
        errors.append(f"Quantity must be a positive number. You entered: {quantity}")

    # 5. If LIMIT order, price is required
    if order_type == "LIMIT":
        if price is None or price <= 0:
            errors.append("Price is required for LIMIT orders and must be positive.")

    # If there are any errors, log them and raise an exception
    if errors:
        for err in errors:
            logger.warning(f"Validation Error: {err}")
        raise ValueError("\n".join(errors))

    logger.info(f"Input validation passed for {symbol} {side} {order_type}")
    return True