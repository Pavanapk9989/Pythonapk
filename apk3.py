sales = [10000, 15000, 20000, 25000]
total = 0
for value in sales:
    total = total + value
print("Total Sales:", total)


rates = [220,340,460,700]
sumof_rates = 0
for totall in rates:
    sumof_rates = sumof_rates + totall
print(sumof_rates)


sales = [12000, 25000, 8000, 35000, 22000]
count = 0
for value in sales:
    if value <= 20000:
        count = count + 1
print("High Sales Count:", count)
