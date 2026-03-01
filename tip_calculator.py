print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? "))
tip = int(input("What percentage tip would you like to give? 10, 12 or 15: "))
people = int(input("How many people to split the bill? "))
tip_percentage = (100 + tip)/100
each_should_pay = bill / people
total_bill = each_should_pay * tip_percentage
print(round(total_bill, 2))
