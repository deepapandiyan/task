import pandas as pd

sentiment = pd.read_csv("fear_greed.csv")
trades = pd.read_csv("trader_data.csv")

sentiment.shape
trades.shape

sentiment.isnull().sum()
trades.isnull().sum()

sentiment.duplicated().sum()
trades.duplicated().sum()

sentiment['Date'] = pd.to_datetime(sentiment['Date'])
trades['time'] = pd.to_datetime(trades['time'])

trades['date'] = trades['time'].dt.date
sentiment['date'] = sentiment['Date'].dt.date

df = pd.merge(trades, sentiment, on='date', how='left')

daily_pnl = df.groupby('date')['closedPnL'].sum()

df['win'] = df['closedPnL'] > 0
win_rate = df.groupby('date')['win'].mean()

trades_per_day = df.groupby('date').size()

df['leverage'].describe()

df['side'].value_counts(normalize=True)

df.groupby('Classification')['closedPnL'].mean()

import seaborn as sns
import matplotlib.pyplot as plt

sns.boxplot(x='Classification', y='closedPnL', data=df)
plt.show()

df.groupby('Classification')['leverage'].mean()
df.groupby('Classification').size()

df['leverage_group'] = df['leverage'].apply(lambda x: 'High' if x > 5 else 'Low')
trade_counts = df.groupby('account').size()
profit = df.groupby('account')['closedPnL'].sum()