from Item15 import Item

head = Item("apple")
fruit = head
fruit = fruit.append("banana")
fruit = fruit.append("peach")
fruit = fruit.last()
fruit.insertBefore("mango")
fruit.prepend("acai")

for x in fruit:
        print("found")
print("not found")

