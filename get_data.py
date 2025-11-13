import requests
import pandas as pd
from sqlalchemy import create_engine

url = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 100,
    "page": 10,
    "sparkline": "true"
}

response = requests.get(url, params=params)
print(response.status_code)

data = response.json()
df = pd.DataFrame(data)[["id", "symbol", "current_price", "market_cap", "last_updated"]]
print(df.head())

engine = create_engine("sqlite:///crypto_data.db")
df.to_sql("crypto_prices", engine, if_exists="replace", index=False)
print("Dane zapisane do bazy!")