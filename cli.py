import argparse
import sys
from client import get_client
from validators import validate_inputs
from orders import place_order
from logging_config import setup_logger

logger = setup_logger()

def main():
    """
    Entry point for the CLI. Parses arguments and places the order.
    """

    # Welcome banner
    print("\n" + "="*55)
    print("     🤖 BINANCE FUTURES TESTNET TRADING BOT")
    print("="*55)

    # Set up argument parser (this reads what you type in the terminal)
    parser = argparse.ArgumentParser(
        description="Place orders on Binance Futures Testnet",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "--symbol", "-s",
        type=str,
        required=True,
        help="Trading pair symbol. Example: BTCUSDT"
    )

    parser.add_argument(
        "--side",
        type=str,
        required=True,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL"
    )

    parser.add_argument(
        "--type", "-t",
        dest="order_type",
        type=str,
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type: MARKET or LIMIT"
    )

    parser.add_argument(
        "--quantity", "-q",
        type=float,
        required=True,
        help="Quantity to buy/sell. Example: 0.01"
    )

    parser.add_argument(
        "--price", "-p",
        type=float,
        required=False,
        default=None,
        help="Price (required for LIMIT orders). Example: 30000"
    )

    # Parse the arguments from the terminal
    args = parser.parse_args()

    logger.info(f"CLI invoked with args: {vars(args)}")

    try:
        # Step 1: Validate inputs
        validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )

        # Step 2: Connect to Binance
        client = get_client()

        # Step 3: Place the order
        place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )

        logger.info("Order process completed successfully.")
        sys.exit(0)  # Exit with code 0 = success

    except ValueError as e:
        print(f"\n❌ Validation Error:\n{e}\n")
        logger.error(f"Validation failed: {e}")
        sys.exit(1)

    except KeyboardInterrupt:
        print("\n\nBot interrupted by user. Goodbye!")
        logger.info("Bot interrupted by user (Ctrl+C).")
        sys.exit(0)

    except Exception as e:
        print(f"\n❌ Something went wrong: {e}\n")
        logger.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()