# Binance Futures Testnet Trading Bot

## Overview
This is a simple CLI-based trading bot for Binance Futures Testnet.
It supports placing MARKET and LIMIT orders (BUY and SELL).

The bot uses REST API with HMAC SHA256 signing for authentication.

---

## Setup Steps

1. Clone the repository or download the zip file.

2. Create a virtual environment (optional but recommended):
   python -m venv venv
   venv\Scripts\activate   (Windows)

3. Install dependencies:
   pip install -r requirements.txt

4. Add your Binance Futures Testnet API credentials in config.py:

   API_KEY = "your_testnet_api_key"
   API_SECRET = "your_testnet_secret_key"

---

## How to Run

### MARKET Order Example:
python main.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001

### LIMIT Order Example:
python main.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.001 --price 50000

---

## Assumptions

- User has a Binance Futures Testnet account.
- API key has Futures trading permissions enabled.
- Testnet account has sufficient USDT balance.
- Internet connection is available.

---

## Features Implemented

- CLI input using argparse
- MARKET and LIMIT orders
- BUY and SELL support
- HMAC SHA256 request signing
- Basic error handling
- Logging of requests and responses