import pandas as pd
from database import get_connection

# 1️⃣ Extract
df = pd.read_csv("data/claims.csv")

# 2️⃣ Transform

# Drop duplicates
df = df.drop_duplicates()

# Convert date columns to datetime
df['claim_date'] = pd.to_datetime(df['claim_date'], errors='coerce')

# Filter invalid claims
df = df[df['claim_amount'] >= 0]

# Fill missing values
df['provider'] = df['provider'].fillna('Unknown')

# create new columns
df['year'] = df['claim_date'].dt.year
df['month'] = df['claim_date'].dt.month

# 3️⃣ Load into MySQL
conn = get_connection()
df.to_sql('claims', conn, if_exists='replace', index=False)
conn.close()

print("ETL completed successfully!")
