product=input("Enter product name: ")
price=float(input("Enter price: "))
quantity=int(input("Enter quantity: "))
member=input("Are you customer member (yess/no): ")

total = price * quantity

if total >= 50000 and member == "yess":
    discount= total * 0.10
else:
    discount=0
final_amount= total -discount

print("\n------BILL SUMMARY--------\n")
print("Product: ", product)
print("total: ", total)
print("Discount: ", discount)
print("Amount to pay: ", final_amount)