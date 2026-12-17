subproduct_price = float(input("Enter Product price : "))
subquantity = int(input ("Enter Quantity  :  " ))
subcoupon = input("Enter Coupon Code : ").strip().upper()
print(f"product price : {subproduct_price}\n Quantity : {subquantity} \n Coupon Code : {subcoupon}")
subtotal = int(subproduct_price*subquantity)
print("Total : ", subtotal)  
print("-"*20)  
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
  
if subtotal>=499:
    print("free delivary")
    delivary = 0
else :

    print("delivary charge 40 Rupee" )
    delivary = subtotal + 40
    print(f"Payment : {delivary}")
if subquantity>=3:
    print("give one gift free ")
else :
    print("no gift ")
