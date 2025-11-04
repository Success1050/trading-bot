from binance import ThreadedWebsocketManager, AsyncClient, BinanceSocketManager
from binance.client import Client
import pandas as pd
api_key = 'Ss9DV34EVUzl6hR1f4g0LFoPfeTslSOXUPWNGrMa95T0cNXt9cJId6CfXQtbkydA'
secret_key = 'IplqcWRu4wlZkPSm4zGWvztZggmFoBkcuCbzMwiVtkUIOHdnHspbYv1DiiUdpiaF'
client = Client(api_key= api_key, api_secret= secret_key,  testnet= True)

tws = ThreadedWebsocketManager()
tws.start()

def simple_bot(msg):
    price = float(msg['c'])
    time= pd.to_datetime(msg['E'], unit = 'ms')

    if int(price) % 10 == 0:
        order = client.create_order(symbol= 'SOLUSDT', type= 'MARKET', side= 'buy', quantity= 2)
        print('\n' + 50* '-')
        print(f'buy {order['executedQty']} SOL for {order['cummulativeQuoteQty']} USDT')
        tws.stop()

tws.start_symbol_miniticker_socket(callback= simple_bot, symbol= 'SOLUSDT')
tws.join()