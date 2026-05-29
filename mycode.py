with open("example.txt","w")as file:
    file.write("my text")
with open("example.txt","r")as file:
   content = file.read()
print(content)
with open("example.txt", "a")as file:
    file.write("nimeengeza")
with open("example.txt","r")as file:
    content=file.read()
    print("na")
    print(content)