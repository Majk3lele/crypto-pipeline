import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///crypto_data.db")
query = """
SELECT symbol, AVG(current_price) AS avg_price
FROM crypto_prices
GROUP BY symbol
ORDER BY avg_price DESC
"""

result = pd.read_sql(query, engine)
print(result)