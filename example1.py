product=input("Enter product name: ")
price=float(input("Enter price: "))
quantity=int(input("Enter quantity:"))
member=input("Is costomer member? (yes/no):")

total=price* quantity

if price >=50000 and member=="yes":
    discount=total*0.10
else:
    discount=0
finalamount=total-discount

print("\n-----BILL SUMMARY----")
print("Product: ", product)
print("Total: ", total)
print("Discoun: ", discount)
print("Amount to pay: ", finalamount  )