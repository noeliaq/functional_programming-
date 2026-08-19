from functools import reduce
from itertools import (groupby)
import json

products = [
    {"name": "Laptop", "price": 999.99, "category": "electronics", "in_stock": True},
    {"name": "Python Book", "price": 39.99, "category": "books", "in_stock": True},
    {"name": "Headphones", "price": 149.99, "category": "electronics", "in_stock": False},
    {"name": "Desk Lamp", "price": 29.99, "category": "home", "in_stock": True},
    {"name": "AI Textbook", "price": 89.99, "category": "books", "in_stock": True},
    {"name": "Monitor", "price": 349.99, "category": "electronics", "in_stock": True},
    {"name": "Notebook", "price": 4.99, "category": "office", "in_stock": True},
    {"name": "Keyboard", "price": 79.99, "category": "electronics", "in_stock": False},
]

def instock(product):
    return {**product, "category": product["category" == True]}

instock_true = [item for item in products if item["in_stock"]] 

print (f"\n******ALL IN-STOCK PRODUCTS*******")
print(instock_true)

def discounted_item(product):
    return {**product, "discounted_price": round(product ["price"] * 0.9, 2)}

discounted_price = [{**item, "discounted_price": round(item["price"] * 0.9, 2 )} for item in products]

print (f"\n******DISCOUNTED PRICE*******")
print (discounted_price)

def category_elec(product):
    return {**product, "price": product["price"] < 200 }

elec_under_200 = [item for item in products if item["price"]<200 and item ["category"]== "electronics"]

print (f"\n******ELECTRONICS UNDER $200*******")
print (elec_under_200)

def sort_by_price(product):
    return {**product, "price": product["price"]}

lowest_price = sorted(products, key=lambda product: product["price"])

print (f"\n******SORTED PRODUCTS BY LOWEST PRICE*******")
print (lowest_price)


#Calculate the total value of all in-stock products (reduce or sum with comprehension)
#acc = accumulator is zero , product is current item in dictionary, and reduce iterates through the already filter products., round to 2 decimal places
total = round(reduce(lambda acc, product: acc + product ["price"], instock_true, 0), 2)

print (f"\n******TOTAL VALUE OF ALL IN-STOCK PRODUCTS*******")
print (f"$ {total}")   

#Group products by category, return a dictionary like {"electronics": [...], "books": [...], ...}
sorted_by_category = sorted(products, key=lambda product: product["category"])

#using groupby() "{"" builds a new dictionary list 
grouped = {
    category: list(items)  #pairs the key -value into dictionary on each iteration. it conversts into a python list of product dictionaries (groupby)
    for category, items in groupby(sorted_by_category, key=lambda product: product["category"])
}

# print (grouped)

#print with indentation and easier to read.

print (f"\n******GROUP PRODUCTS BY CATEGORY*******")
print(json.dumps(grouped, indent=4))



"""PRINTED RESULTS
noeliaquiroga@Noelias-MacBook-Pro functionl programming % python3 data_processor.py

******ALL IN-STOCK PRODUCTS*******
[{'name': 'Laptop', 'price': 999.99, 'category': 'electronics', 'in_stock': True}, {'name': 'Python Book', 'price': 39.99, 'category': 'books', 'in_stock': True}, {'name': 'Desk Lamp', 'price': 29.99, 'category': 'home', 'in_stock': True}, {'name': 'AI Textbook', 'price': 89.99, 'category': 'books', 'in_stock': True}, {'name': 'Monitor', 'price': 349.99, 'category': 'electronics', 'in_stock': True}, {'name': 'Notebook', 'price': 4.99, 'category': 'office', 'in_stock': True}]

******DISCOUNTED PRICE*******
[{'name': 'Laptop', 'price': 999.99, 'category': 'electronics', 'in_stock': True, 'discounted_price': 899.99}, {'name': 'Python Book', 'price': 39.99, 'category': 'books', 'in_stock': True, 'discounted_price': 35.99}, {'name': 'Headphones', 'price': 149.99, 'category': 'electronics', 'in_stock': False, 'discounted_price': 134.99}, {'name': 'Desk Lamp', 'price': 29.99, 'category': 'home', 'in_stock': True, 'discounted_price': 26.99}, {'name': 'AI Textbook', 'price': 89.99, 'category': 'books', 'in_stock': True, 'discounted_price': 80.99}, {'name': 'Monitor', 'price': 349.99, 'category': 'electronics', 'in_stock': True, 'discounted_price': 314.99}, {'name': 'Notebook', 'price': 4.99, 'category': 'office', 'in_stock': True, 'discounted_price': 4.49}, {'name': 'Keyboard', 'price': 79.99, 'category': 'electronics', 'in_stock': False, 'discounted_price': 71.99}]

******ELECTRONICS UNDER $200*******
[{'name': 'Headphones', 'price': 149.99, 'category': 'electronics', 'in_stock': False}, {'name': 'Keyboard', 'price': 79.99, 'category': 'electronics', 'in_stock': False}]

******SORTED PRODUCTS BY LOWEST PRICE*******
[{'name': 'Notebook', 'price': 4.99, 'category': 'office', 'in_stock': True}, {'name': 'Desk Lamp', 'price': 29.99, 'category': 'home', 'in_stock': True}, {'name': 'Python Book', 'price': 39.99, 'category': 'books', 'in_stock': True}, {'name': 'Keyboard', 'price': 79.99, 'category': 'electronics', 'in_stock': False}, {'name': 'AI Textbook', 'price': 89.99, 'category': 'books', 'in_stock': True}, {'name': 'Headphones', 'price': 149.99, 'category': 'electronics', 'in_stock': False}, {'name': 'Monitor', 'price': 349.99, 'category': 'electronics', 'in_stock': True}, {'name': 'Laptop', 'price': 999.99, 'category': 'electronics', 'in_stock': True}]

******TOTAL VALUE OF ALL IN-STOCK PRODUCTS*******
$ 1514.94

******GROUP PRODUCTS BY CATEGORY*******
{
    "books": [
        {
            "name": "Python Book",
            "price": 39.99,
            "category": "books",
            "in_stock": true
        },
        {
            "name": "AI Textbook",
            "price": 89.99,
            "category": "books",
            "in_stock": true
        }
    ],
    "electronics": [
        {
            "name": "Laptop",
            "price": 999.99,
            "category": "electronics",
            "in_stock": true
        },
        {
            "name": "Headphones",
            "price": 149.99,
            "category": "electronics",
            "in_stock": false
        },
        {
            "name": "Monitor",
            "price": 349.99,
            "category": "electronics",
            "in_stock": true
        },
        {
            "name": "Keyboard",
            "price": 79.99,
            "category": "electronics",
            "in_stock": false
        }
    ],
    "home": [
        {
            "name": "Desk Lamp",
            "price": 29.99,
            "category": "home",
            "in_stock": true
        }
    ],
    "office": [
        {
            "name": "Notebook",
            "price": 4.99,
            "category": "office",
            "in_stock": true
        }
    ]
}
noeliaquiroga@Noelias-MacBook-Pro functionl programming % 

"""