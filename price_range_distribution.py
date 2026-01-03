import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/restaurants.csv")

# Check if column exists
if 'price_range' not in df.columns:
    raise ValueError("Column 'price_range' not found in CSV file")

# Calculate percentage distribution
price_counts = df['price_range'].value_counts().sort_index()
price_percentage = (price_counts / price_counts.sum()) * 100

# Plot bar chart
plt.figure(figsize=(8, 5))
price_percentage.plot(kind='bar')

plt.title("Price Range Distribution (%)")
plt.xlabel("Price Range")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()

# Show chart
plt.show()
