import pandas as pd
from database import get_connection
import matplotlib.pyplot as plt
import seaborn as sns

# Connect and read table
conn = get_connection()
df = pd.read_sql("SELECT * FROM claims", conn)
conn.close()

# Summary statistics
print(df.describe())
print(df['provider'].value_counts())

# Trend of claim amounts by month
monthly_claims = df.groupby(['year', 'month'])['claim_amount'].sum().reset_index()
plt.figure(figsize=(10,6))
sns.lineplot(x='month', y='claim_amount', hue='year', data=monthly_claims)
plt.title("Monthly Claim Amount Trend")
plt.show()

# Top providers by claim count
top_providers = df['provider'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=top_providers.index, y=top_providers.values)
plt.xticks(rotation=45)
plt.title("Top 10 Providers by Number of Claims")
plt.show()

# Distribution of claim amounts
plt.figure(figsize=(10,5))
sns.histplot(df['claim_amount'], bins=50)
plt.title("Claim Amount Distribution")
plt.show()
