print ("Username:")
username = input()
print ("Password:")
password = input()
if username == "admin" and password == "not-a-real-password":
    print ("access granted")
else:
    print ("access denied")