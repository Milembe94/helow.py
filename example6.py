amount= float(input('Enter total ammount: '))
member=input("Is customer a member?(yess/no): ")

if amount >= 50000 and member == "yess":
    print("Discount approved")
else:
    
  print("Discount not approved")