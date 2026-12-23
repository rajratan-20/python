
from product import carts
import uuid

orders = []

def payment():

    if not carts:
        print("Your cart is empty")
        return

    print("\n===== ORDER BILLING =====")

    total = 0

    for item in carts:
        print(item["name"], "- Rs.", item["price"])
        total = total + item["price"]

    print("=" * 20)
    print("Total Amount: Rs.", total)

    print("\nEnter Delivery Details")

    name = input("Name: ")
    phone = input("Phone: ")
    address = input("Address: ")
    city = input("City: ")
    pincode = input("Pincode: ")

    if name == "" or phone == "" or address == "" or city == "" or pincode == "":
        print("Please enter complete details")
        return

    print("\n===== PAYMENT METHOD =====")
    print("1. UPI")
    print("2. Debit/Credit Card")
    print("3. Cash on Delivery")

    choice = input("Enter payment choice: ")

    if choice == "1":
        method = "UPI"
        status = "Paid"

    elif choice == "2":
        method = "Debit/Credit Card"
        status = "Paid"

    elif choice == "3":
        method = "Cash on Delivery"
        status = "Pending"

    else:
        print("Invalid payment choice")
        return

    confirm = input("Confirm order (yes/no): ").lower()

    if confirm == "yes":

        order_id = "ORD" + str(uuid.uuid4())[:8].upper()

        order_data = {
            "order_id": order_id,
            "products": carts.copy(),
            "total": total,
            "name": name,
            "phone": phone,
            "address": address,
            "city": city,
            "pincode": pincode,
            "payment_method": method,
            "payment_status": status
        }

        orders.append(order_data)
        carts.clear()

        print("\n===== ORDER SUCCESSFUL =====")
        print("Order ID:", order_id)
        print("Total Amount:", total)
        print("Payment Method:", method)
        print("Payment Status:", status)

    else:
        print("Order Cancelled")
