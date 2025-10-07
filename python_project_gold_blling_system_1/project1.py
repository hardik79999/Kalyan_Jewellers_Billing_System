# --- KALYAN JEWELLERS GOLD BILLING SYSTEM ---

name = input("Enter Customer Name : ")
gender = input("Enter Gender (M/F) : ").lower()
age = int(input("Enter Customer Age : "))

product = input("Enter product name : ")
gram = float(input("Enter gram : "))

# per gram gold price
gold_price = 12000
making_charges_per_gram = 845 

# total price calculation
total_gold_price = gold_price * gram
total_making_charges = making_charges_per_gram * gram
total_amount = total_gold_price + total_making_charges

discount = 0 

# ------------------ MAIN LOGIC ------------------
if gender == "m":
    if age >= 65:
        if total_amount >= 21000 and total_amount <= 31000:
            discount = 20
        elif total_amount > 31000 and total_amount <= 51000:
            discount = 30
        elif total_amount > 51000:
            discount = 35
    else:
        if total_amount >= 21000 and total_amount <= 31000:
            discount = 10
        elif total_amount > 31000 and total_amount <= 51000:
            discount = 20
        elif total_amount > 51000:
            discount = 25

elif gender == "f":
    if age >= 65:
        if total_amount >= 21000 and total_amount <= 31000:
            discount = 25
        elif total_amount > 31000 and total_amount <= 51000:
            discount = 35
        elif total_amount > 51000:
            discount = 40
    else:
        if total_amount >= 21000 and total_amount <= 31000:
            discount = 15
        elif total_amount > 31000 and total_amount <= 51000:
            discount = 25
        elif total_amount > 51000:
            discount = 30

# ------------------ CALCULATION ------------------
discount_amount = (total_gold_price * discount) / 100
final_price = total_amount - discount_amount

# ------------------ OUTPUT ------------------
print("\n----------- BILL DETAILS -----------")
print(f"Customer Name     : {name}")
print(f"Age               : {age}")
print(f"Gender            : {gender.upper()}")
print(f"Product Name      : {product}")
print(f"Purchase Amount   : ₹{total_amount:.2f}")
print(f"Discount Applied  : {discount}%")
print(f"Discount Amount   : ₹{discount_amount:.2f}")
print(f"Final Price       : ₹{final_price:.2f}")
print("------------------------------------")



#print(f"{total_gold_price}  {total_making_charges}")
#print(f"{discount}  {discount_amount}")
#print(f"{discount}  {discount_amount}")