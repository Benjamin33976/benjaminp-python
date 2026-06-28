from Item22 import Item

head = Item("apple")
fruit = head    
fruit = fruit.append("banana")
fruit = fruit.append("grape")

for item in fruit:
        print(item)
if item not in fruit:
        print("not found")
        

