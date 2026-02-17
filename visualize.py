import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


def plot_advanced_trends():
    conn = sqlite3.connect('data/prices.db')
    df = pd.read_sql_query("SELECT timestamp, price FROM price_history", conn)
    conn.close()

    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # 1. Calculate a 7-period Moving Average
    df['MA7'] = df['price'].rolling(window=7).mean()

    # 2. Calculate Daily Percentage Change
    df['pct_change'] = df['price'].pct_change() * 100

    # Create a subplot (2 charts in 1)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

    # Top Chart: Price vs Moving Average
    ax1.plot(df['timestamp'], df['price'], label='Actual Price', alpha=0.5)
    ax1.plot(df['timestamp'], df['MA7'], label='7-Day Trend', color='red', linewidth=2)
    ax1.set_ylabel('Price ($)')
    ax1.legend()
    ax1.set_title('Price Trend Analysis')

    # Bottom Chart: Percentage Change (Volatility)
    ax2.bar(df['timestamp'], df['pct_change'], color='purple', alpha=0.7)
    ax2.set_ylabel('% Daily Change')
    ax2.axhline(0, color='black', linewidth=1)  # Zero line

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_advanced_trends()

