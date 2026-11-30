#variables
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
#conversion

price1=float(item1_price)
qty1=int(item1_qty)
total_price1=float(price1*qty1)

price2=float(item2_price)
qty2=int(item2_qty)
total_price2=float(price2*qty2)

price3=float(item3_price)
qty3=int(item3_qty)
total_price3=float(price3*qty3)

subtotal=float(total_price1 + total_price2 + total_price3)

tax=float(tax_rate)

grand_total=float(subtotal*tax+subtotal)
#formating
print("="*40)
print("Store Receipt".center(40))
print("="*40)
print(f"{item1_name} \t${price1} x {qty1} \t ${price1*qty1}")
print(f"{item2_name} \t${price2:.2f} x {qty2} \t ${price2*qty2:.2f}")
print(f"{item3_name} \t${price3} x {qty3} \t ${price3*qty3}")
print("-"*40)
print(f"Subtotal:\t\t\t${subtotal}")
print(f"Tax ({tax*100}%):\t\t\t${subtotal*tax:.2f}")
print("="*40)
print(f"TOTAL:\t\t\t\t${grand_total:.2f}")
