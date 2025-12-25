print("*---------- TIP CALCULATOR ----------*")
bill = float(inpt("What was the total bill ? \n $ "))
print()
tip = float(input("How much tip like to give ? \n : "))
print()
spilt = float(input("How many peple spilt bill. \n : "))
print()

//logical calculation

total_tip = (tip / 100) * bill
per_tip = total_tip / spilt
bill += total_tip
final_bill = bill / spilt

print("*---------- RECEIPT ----------*")
print(f"\n Tip : $ {round(total_tip, 2)} \n Total Amount : $ {round(bill, 2) \n Per Person Tip : $ {round(per_tip, 2)} \n Total Per Person : $ {round(total_bill, 2)} \n")
print("*-----------------------------*")
