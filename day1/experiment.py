
def calculate_gst(subtotal):
    gst = subtotal + subtotal * 0.1
    return round(gst, 2)

def discount(subtotal:int,percent:int):
    discount = subtotal * percent/100
    return round(discount, 2)

def calculate_total(subtotal, percent):
    subtotal = int(subtotal)
    percent = int(percent)
    gst = calculate_gst(subtotal)
    discount = discount(subtotal,percent)
    return round(subtotal + gst - discount, 2)


raj =calculate_total(1000,2)
print(raj)