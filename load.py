import psycopg2
from psycopg2.extras import execute_values
from transform import transform
from extract import extract

df = transform(extract())

conn = psycopg2.connect("postgresql://postgres:1234@localhost:5432/data_engineering")
cur = conn.cursor()

rows = list(df.itertuples(index=False, name=None))

execute_values(cur, """
    INSERT INTO crypto_prices (extraction_date, coin, price_usd, market_cap, last_update_at)
    VALUES %s
    ON CONFLICT (extraction_date, coin)
    DO UPDATE SET
    price_usd = EXCLUDED.price_usd,
    market_cap = EXCLUDED.market_cap,
    last_update_at = EXCLUDED.last_update_at
""", rows)

conn.commit()
cur.close()
conn.close()