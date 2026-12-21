# Online Shopping Discount Eligibility
order_amount = float(input("Enter order amount: "))
membership = input("Enter membership (yes/no): ").strip().lower()

if order_amount < 0 or order_amount > 100000:
    print("Invalid order amount")
elif membership != "yes" and membership != "no":
    print("Invalid membership status")
else:
    if order_amount >= 5000:
        discount_percent = 15
    elif membership == "yes" and order_amount >= 2000 and order_amount < 5000:
        discount_percent = 10
    else:
        discount_percent = 0

    discount_amount = order_amount * discount_percent / 100
    final_amount = order_amount - discount_amount

    print("Original amount:", order_amount)
    print("Discount percentage:", discount_percent)
    print("Discount amount:", discount_amount)
    print("Final payable amount:", final_amount)
    if discount_percent > 0:
        print("Eligible for discount")
    else:
        print("Not eligible for discount")
