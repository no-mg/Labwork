#сад и цветы 

#внешняя библиотека
class Garden:
    def __init__(self):
        self.beds = {} # посаженные цветов

    def put_in_ground(self, flower_name, quantity): #посадить
        if flower_name in self.beds:
            self.beds[flower_name] += quantity
        else:
            self.beds[flower_name] = quantity

    def count_all(self): #посчитать кол-во
        return len(self.beds)


#клиент умеет работать с add и total
def fill_garden(shop, flowers):
    for flower in flowers:
        shop.add(flower)
    print("Посажено видов цветов", shop.total())

#адаптер
class GardenAdapter:
    def __init__(self, garden):
        self.garden = garden

    def add(self, flower):
        self.garden.put_in_ground(flower, 1)

    def total(self):
        return self.garden.count_all()



garden = Garden()
fill_garden(GardenAdapter(garden), ["Роза", "Тюльпан", "Ромашка", "Ромашка"])
print(garden.beds)