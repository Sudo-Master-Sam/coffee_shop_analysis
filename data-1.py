import numpy as np
import pandas as pd

coffee_names = np.array(['Espresso', 'Latte', 'Cappuccino', 'Mocha', 'Cold Coffee'])
cups_sold = np.array([120, 95, 150, 80, 110])
price_per_cup = np.array([120, 180, 160, 200, 150])

kya_naam_du = {
    'Coffee Name': coffee_names,
    'Cups Sold': cups_sold,
    'Price (₹)': price_per_cup
}

df = pd.DataFrame(kya_naam_du)

df['Revenue'] = df['Cups Sold'] * df['Price (₹)']


most_sold_row = df.loc[df['Cups Sold'].idxmax()]
most_expensive_row = df.loc[df['Price (₹)'].idxmax()]
avg_price = df['Price (₹)'].mean()
total_revenue = df['Revenue'].sum()

print("##########################################")
print("       COFFEE SHOP SALES ANALYSIS REPORT   ")
print("##########################################")
print("\n--- Key Business Insights ---")
print(f"• Most Sold Coffee     : {most_sold_row['Coffee Name']} ({most_sold_row['Cups Sold']} cups)")
print(f"• Most Expensive Coffee: {most_expensive_row['Coffee Name']} (₹{most_expensive_row['Price (₹)']})")
print(f"• Average Coffee Price : ₹{avg_price}")
print(f"• Total Revenue Earned : ₹{total_revenue}")
print("##########################################")