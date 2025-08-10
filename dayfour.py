inventory = {}

def add_items(name,quantity,price,category):
    if name in inventory:
        print(f" '{name}' already exist.Quantity updated")
        inventory[name]['quantity'] += quantity
    else:
        inventory[name]={
            'quantity':quantity,
            'price':price,
            'category':category
        }
    print(f"'{name}' added/updated")

def remove_item(name):
    if name in inventory:
        del inventory[name]
        print(f"'{name}' deleted")
    else:
        print(f"'{name}' not found")

def update_items(name,price=None,quantity=None):
    if name in inventory:
        if price is not None:
            inventory[name]['price'] = price
        if quantity is not None:
            inventory[name]['quantity'] = quantity
        print(f"'{name}' updated")
    else:
        print(f"{name} not found")

def sorted_list(by='name'):
    return list(inventory.items())

def category():
    return set(item['category'] for item in inventory.values())
    
    

add_items('banana',2,20,'fruits')
remove_item('banana')
add_items('shirt',3,200,'Dress')
update_items('shirt',4,400)

for x,y in sorted_list():
    print(f"{x}:{y}")

print(category())
add_items('mango',1,20,'fruits')
print(category())