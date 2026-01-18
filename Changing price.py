class computer:
    def __init__(self):
        self.__maxprice = 900
    def getmaxprice(self):
        print("Selling price: ",self.__maxprice)
    def setmaxprice(self,price):
        self.__maxprice=price
a = computer()
a.getmaxprice()
a.__maxprice = 2000
a.getmaxprice()
a.setmaxprice(2000)
a.getmaxprice()