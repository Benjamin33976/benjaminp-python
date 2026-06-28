class Item:

    def __init__(self, obj):
        self._object = obj
        self._next = None
        self._prev = None

    @property
    def object(self):
        return self._object
    
    def after(self):
        if self._next != None:
            return self._next
        elif self._next == None:
            return self
    
    def before(self):
        if self._prev != None:
            return self._prev
        elif self._prev == None:
            return self
        
    def append(self, obj):
        last = self.last()
        newItem = Item(obj)
        newItem._prev = last
        last._next = newItem
        return newItem
        
    def prepend(self, obj):
        first = self.first()
        newItem = Item(obj)
        newItem._next = first
        first._prev = newItem
        return newItem
    
    def last(self):
        iter = self
        while iter._next != None:
            iter = iter._next
        return iter
    
    def first(self):
        iter = self
        while iter._prev != None:
            iter = iter._prev
        return iter
    
    def insertAfter(self, obj):
        newItem = Item(obj)
        if self._next != None:
            newItem._prev = self
            newItem._next = self._next
            self._next._prev = newItem  
            self._next = newItem
            return newItem
        elif self._next == None:
            newItem._prev = self
            self._next = newItem
            return newItem
        
    def insertBefore(self, obj):
        newItem = Item(obj)
        if self._prev != None:
            newItem._next = self
            newItem._prev = self._prev
            self._prev._next = newItem
            self._prev = newItem
            return newItem
        elif self._prev == None:
            newItem._next = self
            self._prev = newItem
            return newItem
        
    def extract(self):
        if self._prev == None:
            if self._next != None:
                if self._prev == None:
                    self._next._prev = None
                    rest = self._next
                    self._next = None
                    self._prev = None
            elif self._next == None:
                rest = Item()
                self._next = None
                self._prev = None
        elif self._prev != None:
            if self._prev == None:
                self._next._prev = None
                rest = self._next
                self._next = None
                self._prev = None
            elif self._prev != None:
                if self._next == None:
                    self._prev._next = None
                    rest = self._prev
                    self._next = None
                    self._prev = None
                elif self._next != None:
                    self._prev._next = self._next
                    self._next._prev = self._prev
                    rest = self._prev
                    self._next = None
                    self._prev = None
    
    def forEach(self, caller):
        iter = self.first()
        while True:
            caller.withItem(iter._object)
            if iter._next == None:
                break
            iter = iter._next

    def __iter__(self):
        self._iter_node = self.first()
        return self
    
    def __next__(self):
        if self._iter_node == None:
            raise StopIteration
        target = self._iter_node._object
        self._iter_node = self._iter_node._next
        return target

    def count(self):
        iter = self.first()
        if iter._object == None:
            count = 0
        if iter._object != None:
            count = 1
        while True:
            if iter._next == None:
                break
            iter = iter._next
            count += 1
        return count
    
    def at(self, n):
        iter = self.first()
        if iter._object != None:
            count = 0
        while True:
            if count < n:
                if iter._next == None:
                    iter = None
                    raise Exception("Index out of bounds")
                elif iter._next != None:
                    iter = iter._next
                    count += 1
            else:
                break
        return iter
    
    def clear(self):
        iter = self.first()
        while True:
            if iter._next == None:
                iter = iter._next
                iter._prev._prev = None
                iter._prev._next = None
                iter._prev._object = None
            if iter._next != None:
                break
        iter._prev._prev = None
        iter._prev._object = None
    
    def has(self, obj):
        if iter._object != None:
            iter = self.first()
            while True:
                if iter != None:
                    if iter._object == obj:
                        raise Exception("Index out of bounds")
                    elif iter._object != obj:
                        iter = iter._next
                if iter == None:
                    break
            return iter
        
    def toList(self):
        list = []
        iter = self.first()
        if iter._object is not None:
            while True:
                list.append(iter._object)
                if iter._next == None:
                    break
                elif iter._next != None:
                    iter = iter._next   
        return list
    
    def fromList(self, list):
        for item in list:
            self.append(item)

    def genny(self):
        iter = self.first()
        while True:
            yield iter._object
            if iter._next == None:
                break
            if iter._next != None:
                iter = iter._next

