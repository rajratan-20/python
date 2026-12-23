
from product import products , carts
from login import login_id
import order


def add_to_cart(category):

    print("\nAvailable Products:")

    for item in products[category]:
        print(item)

    product_id = input("Enter Product ID: ")

    for item in products[category]:

        if str(item["id"]) == product_id:

            carts.append(item.copy())

            print("Product added to cart successfully!")
            return

    print("Product not found!")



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
            print("Electronics")
            print("Mobile")
            print("Fashion")
            print("Books")
            select = input("Enter your choice: ").strip().lower()
            if select == "electronics":
                add_to_cart("electronics")
            elif select == "mobile":
                add_to_cart("mobile")
            elif select == "fashion":
                add_to_cart("fashion")
            elif select == "books":
                add_to_cart("books")
            else:
                print("Invalid choice")
        elif choice == "2":
            print("Add to cart")
            print("Remove from cart")
            print("View cart")
            select = input("Enter your choice: ").strip().lower()
            if select == "add":
                print("itni jaldi kya hain")
            elif select == "remove":
                print("kyu jada kharcha ho gaya kya ")
            elif select == "view cart":
                print("bahut jada product hain")
            else:
                print("Invalid choice")
        elif choice == "3":
                order.payment()
        elif choice == "4":
            print("You selected logout")
            break
        else:
            print("Invalid choice")
main()               

















































































































