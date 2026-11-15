
# по сути это тот же for. Итератор все перебирает 
class Iterator:
    def __init__(self, items):
        self.items = items
        self.position = 0
    
    def has_next(self):
        return self.position < len(self.items)
    
    def get_next(self):
        item = self.items[self.position]
        self.position += 1
        return item

# делаем наш список 
class Group:
    def __init__(self):
        self.items = []
    
    def add(self, item):
        self.items.append(item)
    
    def create(self):
        return Iterator(self.items)

# тут делаем 
group = Group()
group.add('a')
group.add(2)
group.add(3)

# применяем итератор 
iterator = group.create()
while iterator.has_next():
    print(iterator.get_next())