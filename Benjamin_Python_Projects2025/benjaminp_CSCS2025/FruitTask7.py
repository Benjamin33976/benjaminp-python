from Item import Item


head = Item("apple")
fruit = head
fruit = fruit.append("banana")
fruit = fruit.append("peach")

iter = head
print (iter.object)
iter = iter.next
print (iter.object)
iter = iter.next
print (iter.object)
iter = iter.prev
print (iter.object)
iter = iter.prev
print (iter.object)