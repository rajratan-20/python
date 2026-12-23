
from login import login_id




def main():
    
    while True:
        login_id
        print("-" * 20)
        print("Welcome to PyKart")
        print("-" * 20)

        print("1. product")
        print("2. add to cart")
        print("3. check order")
        print("4. logout")

        choice = input("Enter your choice: ").strip().lower()

        if choice == "1":
            print("You selected product")
            print(" Electronics")
            print(" Mobile") 
            print(" Fashion")
            print(" Books")
            select = input("Enter your choice: ").strip().lower()
            if select == "1":
                print("You selected Electronics")
            elif select == "mobile":
                print("You selected Mobile")
            elif select == "fashion":
                print("You selected Fashion")
            elif select == "books":
                print("You selected Books")
            else:
                print("Invalid choice")
        elif choice == "2":
            print("Add to cart")
            print("Remove from cart")
            print("View cart")
            print("Check out")
        elif choice == "3":
            print("You selected check order")
        elif choice == "4":
            print("You selected logout")
            break
        else:
            print("Invalid choice")
main()               

















































































































