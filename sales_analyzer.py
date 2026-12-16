import csv

sales = []

# get all the data

with open('sales_data.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        row['quantity'] = int(row['quantity'])
        row['price'] = float(row['price'])
        sales.append(row)

# do all the calculations

total_revenue = sum(sale['quantity'] * sale['price'] for sale in sales)

revenue_per_product = {}

for sale in sales:
    product = sale['product']
    revenue = sale['quantity'] * sale['price']
    if product in revenue_per_product:
        revenue_per_product[product] += revenue
    else:
        revenue_per_product[product] = revenue

quantity_sold_per_product = {}

for sale in sales:
    product = sale['product']
    quantity = sale['quantity']
    if product in quantity_sold_per_product:
        quantity_sold_per_product[product] += quantity
    else:
        quantity_sold_per_product[product] = quantity

revenue_per_day = {}

for sale in sales:
    date = sale['date']
    revenue = sale['quantity'] * sale['price']
    if date in revenue_per_day:
        revenue_per_day[date] += revenue
    else:
        revenue_per_day[date] = revenue

highest_revenue_day = max(revenue_per_day, key=revenue_per_day.get)

# write a formatted summary to a text file

with open('sales_summary.txt', 'w') as file:
    file.write("SALES SUMMARY\n")
    file.write("=" * 40 + "\n\n")
    file.write(f"Total Revenue: ${total_revenue:.2f}\n\n")
    file.write("Revenue per Product:\n")
    for product, revenue in revenue_per_product.items():
        file.write(f"{product}: ${revenue:.2f}\n")
    file.write("\nQuantity Sold per Product:\n")
    for product, quantity in quantity_sold_per_product.items():
        file.write(f"{product}: {quantity} units\n")
    file.write(f"\nHighest Revenue Day: {highest_revenue_day} with ${revenue_per_day[highest_revenue_day]:.2f}\n")

# write summary csv with columns product, total_quantity, total_revenue

with open('sales_summary.csv', 'w', newline='') as file:

    writer = csv.DictWriter(file, fieldnames=['product', 'total_quantity', 'total_revenue'])
    
    writer.writeheader()
    
    for product in revenue_per_product:
        writer.writerow({
            'product': product,
            'total_quantity': quantity_sold_per_product[product],
            'total_revenue': revenue_per_product[product]
        })