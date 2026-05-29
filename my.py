username="milembe"
passwerd="1234"
print("\n")
print("Account forcreated successifully👌👌👌👌👌👌👌")

atempt=3
while atempt>0:
    user=input("Enter user name :")
    pasw=input("Enter passwerd :")
    if user==username.lower() and pasw==passwerd:
        print("log in successifully🎉🎉🎉🎉🎉👏👏")
        break
    else:
         atempt-=1
         print("wrong: atempts left:",atempt)
if atempt==0:
    print("account locked🔏🔏🔏")