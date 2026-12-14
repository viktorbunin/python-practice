item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"   # 7.5% sales tax

item1_price_float = float(item1_price)
item1_qty_int = int(item1_qty)

item2_price_float = float(item2_price)
item2_qty_int = int(item2_qty)

item3_price_float = float(item3_price)
item3_qty_int = int(item3_qty)

tax_rate_float = float(tax_rate)

item1_total = item1_price_float * item1_qty_int
item2_total = item2_price_float * item2_qty_int
item3_total = item3_price_float * item3_qty_int

subtotal = item1_total + item2_total + item3_total
tax_amount = subtotal * tax_rate_float

total = subtotal + tax_amount

print("=" * 40)
print(f"{' ' * 10}STORE RECEIPT")
print("=" * 40)

print(f"{item1_name:<15} ${item1_price_float:.2f} x {item1_qty_int} {f'${item1_total:.2f}':>9}")
print(f"{item2_name:<15} ${item2_price_float:.2f} x {item2_qty_int} {f'${item2_total:.2f}':>9}")
print(f"{item3_name:<15} ${item3_price_float:.2f} x {item3_qty_int} {f'${item3_total:.2f}':>9}")
print("-" * 40)
print(f"{'Subtotal:'} {f'${subtotal:.2f}':>26}")
print(f"{'Tax'} {f'({tax_rate_float *100}%): {f'${tax_amount:.2f}':>23}'}")
print("=" * 40)
print(f"{'TOTAL:'} {f'${total:.2f}':>29}")
print("=" * 40)