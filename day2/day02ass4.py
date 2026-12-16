product = {"name":"Sweater",
           "price":1000,
           "location" : "mumbai",
           "contact":1231231230
           }

print(product.get("name"))
print(product.get("discount",0))
product["price"]=1500
print(product)
public=product.copy()
print("public:",public)