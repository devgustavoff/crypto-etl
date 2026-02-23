import pandas as pd
from datetime import datetime

def transform(datas):
    coins = []

    for coin_name, values in datas.items():
        coin = {
            "extraction_date": datetime.now(),
            "coin": coin_name,
            "price_usd": values.get('usd'),
            "market_cap": values.get('usd_market_cap'),
            "last_update_at": values.get("last_updated_at")
        }

        coins.append(coin)

    df_coins = pd.DataFrame(coins)
    df_coins["last_update_at"] = pd.to_datetime(df_coins["last_update_at"])

    return df_coins