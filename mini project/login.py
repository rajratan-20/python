



def login_id():
 print("="*20)
print(" Login")
print("="*20)
login_id = input("Enter login ID: ").strip()
login_id = login_id.lower().strip().replace(" ","")
password = input("Enter password: ").strip()   
while True:
    if login_id == "rajratan" and password == "12345678":
        print("Welcome to PyKart")
        break
    else:
        print("Invalid login")
        print("Please try again")
        login_id = input("Enter login ID: ").strip()
        login_id = login_id.lower().strip().replace(" ","")
        password = input("Enter password: ").strip()
        
    break   
    