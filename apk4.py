sales = 75000
if sales > 50000:
    print("High Sales")


#if else

sales = 400000
if sales >= 50000:
    print("Target Achieved")
else:
    print("Target Not Achieved")


#else if
sales = 75000

if sales >= 100000:
    print("Excellent Sales")

elif sales >= 50000:
    print("Good Sales")

else:
    print("Low Sales")



# 5. ANALYTICS EXAMPLE - CUSTOMER CATEGORY
# ============================================================

purchase_amount = 65000

if purchase_amount >= 100000:
    customer_type = "Platinum"

elif purchase_amount >= 50000:
    customer_type = "Gold"

elif purchase_amount >= 25000:
    customer_type = "Silver"

else:
    customer_type = "Regular"


print("Customer Type:", customer_type)