# это очень странный банкомат? он отдает только 1 купюру

#это хотим обработать
class Request:
    def __init__(self, amount):
        self.amount = amount

# так обрабатываем
class Handler:
    def __init__(self, value):
        self.value = value
        self.next_money = None

    #для цепочки
    def next(self, next_money):
        self.next_money = next_money

    #передает дальше(или завершает с ошибкой)
    def handle(self, request):
        if request.amount == self.value:
            print(f"Купюра {self.value} выдана")
            return

        if self.next_money is not None:
            print(f"Купюра {self.value} не подходит")
            self.next_money.handle(request)
            
        else:
            print(f"Ошибка {request.amount} не получится")
