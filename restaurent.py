class Restaurent():

    def Chef(self):
        message = "I can Cook Food..whatever is in the Menu."
        print(message)

    def Waiter(self):
        message = "I can take an order."
        print(message)

    def Receiptionist(self):
        message = "Welcome to Billy's restaurent."
        print(message)

    def cleaner(self):
        message = "I can clean the restaurent."
        print(message)


a = Restaurent()
a.Chef()
a.Waiter()
a.Receiptionist()
a.cleaner()
