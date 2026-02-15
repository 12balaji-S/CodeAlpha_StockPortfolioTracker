"""
Stock Portfolio Tracker
CodeAlpha Internship Task
"""

# Hardcoded stock prices dictionary
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 380,
    "AMZN": 175,
    "NVDA": 480,
    "META": 350,
    "NFLX": 450
}

def display_available_stocks():
    """Display available stocks and their prices."""
    print("\n" + "="*50)
    print("AVAILABLE STOCKS:")
    print("="*50)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")
    print("="*50)

def get_portfolio_input():
    """
    Get stock names and quantities from user.
    Returns a dictionary of stock_symbol: quantity
    """
    portfolio = {}
    
    print("\n--- Enter Your Portfolio ---")
    print("Enter stock symbol and quantity (or 'done' to finish)")
    
    while True:
        user_input = input("\nEnter stock symbol (or 'done'): ").strip().upper()
        
        if user_input == 'DONE':
            break
        
        if user_input not in STOCK_PRICES:
            print(f"  Warning: {user_input} not in available stocks!")
            print(f"  Available: {', '.join(STOCK_PRICES.keys())}")
            continue
        
        try:
            quantity = int(input(f"Enter quantity for {user_input}: "))
            if quantity <= 0:
                print("  Quantity must be positive!")
                continue
            portfolio[user_input] = quantity
            print(f"  Added {quantity} shares of {user_input}")
        except ValueError:
            print("  Invalid quantity! Please enter a number.")
    
    return portfolio

def calculate_portfolio_value(portfolio):
    """
    Calculate total portfolio value.
    Returns list of tuples: (symbol, quantity, price, total_value)
    """
    holdings = []
    total_value = 0
    
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = quantity * price
        total_value += value
        holdings.append((symbol, quantity, price, value))
    
    return holdings, total_value

def display_portfolio(holdings, total_value):
    """Display portfolio summary."""
    print("\n" + "="*60)
    print("PORTFOLIO SUMMARY")
    print("="*60)
    print(f"{'Symbol':<10} {'Qty':<8} {'Price':<12} {'Value':<15}")
    print("-"*60)
    
    for symbol, quantity, price, value in holdings:
        print(f"{symbol:<10} {quantity:<8} ${price:<11} ${value:<14,.2f}")
    
    print("-"*60)
    print(f"{'TOTAL':<28} ${total_value:,.2f}")
    print("="*60)

def save_to_csv(holdings, total_value, filename="portfolio.csv"):
    """Save portfolio to CSV file."""
    try:
        with open(filename, 'w') as f:
            f.write("Symbol,Quantity,Price,Value\n")
            for symbol, quantity, price, value in holdings:
                f.write(f"{symbol},{quantity},{price},{value}\n")
            f.write(f"TOTAL,,,{total_value}\n")
        print(f"\nPortfolio saved to {filename}")
        return True
    except Exception as e:
        print(f"\nError saving file: {e}")
        return False

def save_to_txt(holdings, total_value, filename="portfolio.txt"):
    """Save portfolio to text file."""
    try:
        with open(filename, 'w') as f:
            f.write("="*60 + "\n")
            f.write("PORTFOLIO SUMMARY\n")
            f.write("="*60 + "\n")
            f.write(f"{'Symbol':<10} {'Qty':<8} {'Price':<12} {'Value':<15}\n")
            f.write("-"*60 + "\n")
            
            for symbol, quantity, price, value in holdings:
                f.write(f"{symbol:<10} {quantity:<8} ${price:<11} ${value:<14,.2f}\n")
            
            f.write("-"*60 + "\n")
            f.write(f"{'TOTAL':<28} ${total_value:,.2f}\n")
            f.write("="*60 + "\n")
        
        print(f"\nPortfolio saved to {filename}")
        return True
    except Exception as e:
        print(f"\nError saving file: {e}")
        return False

def main():
    """Main function to run the stock portfolio tracker."""
    print("\n" + "="*60)
    print("    STOCK PORTFOLIO TRACKER")
    print("    CodeAlpha Internship Task")
    print("="*60)
    
    # Display available stocks
    display_available_stocks()
    
    # Get portfolio input
    portfolio = get_portfolio_input()
    
    if not portfolio:
        print("\nNo stocks added to portfolio!")
        return
    
    # Calculate portfolio value
    holdings, total_value = calculate_portfolio_value(portfolio)
    
    # Display portfolio
    display_portfolio(holdings, total_value)
    
    # Ask to save to file
    save_choice = input("\nSave to file? (csv/txt/no): ").strip().lower()
    
    if save_choice == 'csv':
        save_to_csv(holdings, total_value)
    elif save_choice == 'txt':
        save_to_txt(holdings, total_value)
    else:
        print("\nPortfolio not saved to file.")
    
    print("\nThank you for using Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()
