print ("What is your name?")
name = input()
if name := name.strip():
    print (f"Hello, {name}!")
else:
    print ("Hello, stranger!")