class Item:
    object = None
    next = None
    prev = None

    def __init__(self,obj = None):
        self.object = obj

    def append(self, obj):  
        last = self.last()
        newItem = Item(obj)
        newItem.prev = last
        last.next = newItem
        return newItem

    def last(self):
        iter = self
        while True:
                if iter.next == None:
                    break
                iter = iter.next
        return iter