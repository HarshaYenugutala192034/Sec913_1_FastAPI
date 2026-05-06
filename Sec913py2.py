products = [
    {"name": "Laptop" , "price": 70000},
    {"name": "Mobile" , "price": 20000},
    {"name": "Tablet" , "price": 30000},
    {"name": "Headphones" , "price": 2000},
] 

#Define range
min_price = int(input("Enter min price: "))
max_price = int(input("Enter max price: "))

#filter products 
filtered = [p for p in products if min_price <= p["price"]]

#Sort by price(ascending)
sorted_products = sorted(filtered, key=lambda x: x["price"])

#Display result 
for p in sorted_products:
  print(p["name"], "-", p["price"])