# main.py

import argparse
import logging
import sys
from client import BinanceFuturesClient


def setup_logger():
    logging.basicConfig(
        filename="trading_bot.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading symbol e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--order_type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        if args.order_type.upper() == "LIMIT" and args.price is None:
            raise ValueError("LIMIT order requires --price")

        client = BinanceFuturesClient()

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol     : {args.symbol}")
        print(f"Side       : {args.side}")
        print(f"Type       : {args.order_type}")
        print(f"Quantity   : {args.quantity}")
        if args.order_type.upper() == "LIMIT":
            print(f"Price      : {args.price}")
        print("===================================\n")

        response = client.place_order(
            symbol=args.symbol.upper(),
            side=args.side.upper(),
            order_type=args.order_type.upper(),
            quantity=args.quantity,
            price=args.price
        )

        # Check Binance error response
        if "code" in response and response["code"] < 0:
            print("❌ Order Failed!")
            print("Error Code:", response.get("code"))
            print("Error Msg :", response.get("msg"))
            sys.exit(1)

        print("✅ Order Placed Successfully!\n")
        print("Order ID     :", response.get("orderId"))
        print("Status       :", response.get("status"))
        print("Executed Qty :", response.get("executedQty"))
        print("Avg Price    :", response.get("avgPrice"))

    except Exception as e:
        print("❌ Error:", str(e))


if __name__ == "__main__":
    main()