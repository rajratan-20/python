correct_Email = "rajratanyadav@gmail.com"
correct_password = "Raj@1234" 
wallet=1000.0
metro_cities = {"mumbai", "delhi", "bangalore","chennai","kolkata"}
email = input("Enter Your Email :").strip()
password = input("Enter Your Password :").strip()
if email=="" or password=="" :
    print("Email and passward Cannot be empty!!")
elif email == correct_Email and password == correct_password :
    print("login successful!!")
    order_amount = float(input("Enter the order amount: Rs."))
    if order_amount>wallet:
        moreamount = order_amount-wallet
        print(f"Insufficient balance in wallet !! You need Rs.{moreamount} more")
    else:
        city=input("Enter your city:").strip().lower()
        if city in metro_cities:
            print("Delivary in 2 Days !!")
        else : 
            print("Delivary in 5 days")
        remaining_balance = round(wallet - order_amount, 2)
        print(f"Remaining balance in wallet : Rs.{remaining_balance}")
else :
    print("Invalid Email or Password !!")