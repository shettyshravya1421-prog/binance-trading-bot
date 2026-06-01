# 🤖 Binance Futures Testnet Trading Bot

A Python CLI trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M).

---

## 📁 Project Structure
trading_bot/
├── bot/
│   ├── init.py
│   ├── client.py         # Binance API connection
│   ├── orders.py         # Order placement logic
│   ├── validators.py     # Input validation
│   ├── logging_config.py # Logging setup
│   └── cli.py            # CLI entry point
├── logs/                 # Auto-created; stores log files
├── .env                  # Your API keys (never commit this!)
├── requirements.txt
└── README.md
---

## ⚙️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/trading_bot.git
cd trading_bot