items=0
def add_item():
    global items
    items=items+1
def remove_item():
    global items
    items=items-1

add_item()
add_item()
add_item()
print(items)
remove_item()
print(items)
