import pandas as pd
import matplotlib.pyplot as plt


# Créer les données
data = {
    'Date': ['2025-03-01', '2025-03-01', '2025-03-02', '2025-03-02'],
    'Product': ['Laptop', 'Mouse', 'Laptop', 'Keyboard'],
    'Quantity Sold': [5, 15, 3, 8],
    'Revenue ($)': [5000, 300, 3000, 800]
}

# Créer le DataFrame
df = pd.DataFrame(data)

# Sauvegarder en CSV
df.to_csv('sales_data.csv', index=False)

print("Le fichier 'sales_data.csv' a été créé avec succès !")

# 1 Charger le CSV
df = pd.read_csv('sales_data.csv')

# 2 Calculer le revenu total
total_revenue = df['Revenue ($)'].sum()

# 3 Trouver le produit le plus vendu (quantité)
best_selling_product_row = df.groupby('Product')['Quantity Sold'].sum().idxmax()
best_selling_quantity = df.groupby('Product')['Quantity Sold'].sum().max()

# 4 Identifier le jour avec le plus de ventes
highest_sales_day_row = df.groupby('Date')['Revenue ($)'].sum().idxmax()
highest_sales_amount = df.groupby('Date')['Revenue ($)'].sum().max()

# 5 Sauvegarder les résultats dans sales_summary.txt
summary = f"""Total Revenue: ${total_revenue}
Best-Selling Product: {best_selling_product_row} ({best_selling_quantity} units sold)
Highest Sales Day: {highest_sales_day_row} (${highest_sales_amount})
"""

with open('sales_summary.txt', 'w') as f:
    f.write(summary)

# 6 Afficher les insights
print(summary)

# Bonus : Visualiser les tendances de ventes
# Somme des revenus par jour
daily_sales = df.groupby('Date')['Revenue ($)'].sum()

plt.figure(figsize=(10,5))
plt.plot(daily_sales.index, daily_sales.values, marker='o')
plt.title('Daily Revenue Trend')
plt.xlabel('Date')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
