import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import warnings
warnings.filterwarnings('ignore')

def fetch_price_data(tickers, period="1y"):
    """Fetch adjusted close prices"""
    data = yf.download(tickers, period=period, progress=False)
    
    # Handle MultiIndex columns - get 'Close' prices
    if 'Close' in data.columns.get_level_values(0):
        close_data = data['Close']
    else:
        close_data = data  # Fallback if structure is different
    
    if isinstance(close_data, pd.Series):
        close_data = pd.DataFrame({tickers[0]: close_data})
    
    valid_data = {t: close_data[t].dropna() for t in tickers if t in close_data.columns and not close_data[t].isna().all()}
    return valid_data

def calculate_returns(price_data):
    """Calculate monthly log returns"""
    returns = {}
    for ticker, prices in price_data.items():
        monthly_prices = prices.resample('M').last()  # Last price of each month
        monthly_returns = np.log(monthly_prices / monthly_prices.shift(1)).dropna()
        returns[ticker] = monthly_returns
    return returns

def calculate_beta(stock_returns, market_returns):
    """Calculate beta and R² using linear regression"""
    df = pd.concat([stock_returns, market_returns], axis=1).dropna()
    X = df.iloc[:,1].values.reshape(-1,1)
    y = df.iloc[:,0].values
    model = LinearRegression()
    model.fit(X, y)
    beta = model.coef_[0]
    r2 = model.score(X, y)
    return beta, r2

def plot_beta_chart(beta_results, output_file='beta_chart.png'):
    """Plot beta bar chart"""
    tickers = list(beta_results.keys())
    betas = [beta_results[t]['beta'] for t in tickers]
    colors = ['green' if b < 1 else 'red' if b > 1 else 'blue' for b in betas]

    plt.figure(figsize=(10,6))
    bars = plt.bar(tickers, betas, color=colors)
    plt.axhline(y=1, color='black', linestyle='--', alpha=0.7)
    
    for bar, ticker in zip(bars, tickers):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                 f"{beta_results[ticker]['beta']:.2f}", ha='center', va='bottom', fontsize=10)
    
    plt.ylabel('Beta (β)')
    plt.xlabel('Stocks')
    plt.title('Stock Beta Values (Monthly Returns)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.show()
    print(f"\nChart saved as {output_file}")

def main():
    print("Stock Beta Calculator (Monthly Returns)")
    
    # Time period selection
    period_options = ['1y', '3y', '5y', '10y']
    while True:
        period = input(f"Enter time period {period_options} (default 1y): ").strip()
        if not period:
            period = "1y"
            break
        if period in period_options:
            break
        print("Invalid option. Choose from 1y, 3y, 5y, 10y.")
    
    # Number of stocks
    while True:
        try:
            n = int(input("Enter number of stocks: "))
            if n > 0:
                break
            print("Enter a positive number.")
        except:
            print("Enter a valid number.")
    
    stock_tickers = []
    for i in range(n):
        ticker = input(f"Stock {i+1} ticker: ").upper().strip()
        stock_tickers.append(ticker)
    
    index_ticker = input("Enter market index ticker (e.g., ^GSPC): ").upper().strip()
    
    all_tickers = stock_tickers + [index_ticker]
    price_data = fetch_price_data(all_tickers, period)
    
    if index_ticker not in price_data:
        print(f"Failed to fetch index data for {index_ticker}. Exiting.")
        return
    
    valid_stocks = [t for t in stock_tickers if t in price_data]
    if not valid_stocks:
        print("No valid stock data available. Exiting.")
        return
    
    returns_data = calculate_returns(price_data)
    market_returns = returns_data[index_ticker]
    
    beta_results = {}
    for ticker in valid_stocks:
        beta, r2 = calculate_beta(returns_data[ticker], market_returns)
        beta_results[ticker] = {'beta': beta, 'r_squared': r2}
        print(f"{ticker}: Beta = {beta:.3f}, R² = {r2:.3f}")
    
    plot_beta_chart(beta_results)

if __name__ == "__main__":
    main()
