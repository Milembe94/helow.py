username= "abram"
paswerd="1234"
atempt = 3
while atempt > 0 :
    user=input("entr user name :")
    pasw=input("enter paswerd :")
    if user== username and pasw== paswerd:
        print("login successifull")
        break
    else:
        atempt-=1
        print("wrong atempt left:", atempt)
if atempt ==0:
   print("account locked")        