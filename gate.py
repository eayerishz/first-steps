import os
expected_password = os.environ.get("GATE_PASSWORD", "")

print ("Username: ")
username = input()
print ("Password: ")
password = input()

if not expected_password:                      
    print("gate is not configured")             
elif username == "admin" and password == expected_password:          
    print("access granted")
else:
    print("access denied")