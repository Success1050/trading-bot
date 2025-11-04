# SOLUSDT Trading Bot

A simple Python bot that monitors SOL/USDT prices on Binance Testnet and executes a market buy order when the price reaches a multiple of 10. Built using **Binance Python SDK**, **Pandas**, and WebSocket streaming.

## Features

- Real-time price monitoring via Binance WebSocket
- Automatic market buy on specified price conditions
- Works on Binance Testnet for safe testing
- Logs executed orders and price updates

## Requirements

- Python 3.9+
- `python-binance` library
- `pandas`

Install dependencies:
```bash
pip install python-binance pandas
