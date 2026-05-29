balance=5000
def chek_balance():
    print("balance yako ni {balance} TSH")

def deposit():
    global balance
    amount = float(input( "ingiza kiasi cha deposit:"))
    balance +=amount
    print(f"deposit imefanikiwa amount mpya: {balance}TSH")
def withdraw():
    global balance
    amount =float(input("ingiza kiasi cha withdraw:"))
    if amount>balance:
        print("hakuna fedha za kutosha")
    else:
        balance-=amount
        print("withdaw imefanikiwa balance mpya:{balance}TSH")
while True:
    print("\n------ATM MENU --------")
    print("1. check balance")  
    print("2. deposit") 
    print("3. withdraw") 
    print("4. Exit")
    