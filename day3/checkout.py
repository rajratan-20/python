subproduct_price = float(input("Enter Product price : "))
subquantity = int(input ("Enter Quantity  :  " ))
subcoupon = input("Enter Coupon Code : ").strip().upper()
print(f"product price : {subproduct_price}\n Quantity : {subquantity} \n Coupon Code : {subcoupon}")
subtotal = int(subproduct_price*subquantity)
print("Total : ", subtotal)  
if subtotal>=500 and subcoupon=="NEW10":
    print("Coupon applied: 10% off")
    discount = subtotal*0.1
    print(f"discount : {discount}")
    subtotal = subtotal - discount
    print(f"total : {subtotal}")
    
       
elif subtotal<500 and subcoupon=="NEW10":
    print("NEW10 needs an order of RS.500 or more")
    discount = 0
    
else :
    print("No discount applied")   
    discount = 0
  
