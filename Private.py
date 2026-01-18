class hi:
    __var = 7
    def method(self):
        print("I am not a private method!","But i can access private variable",hi.__var)
    def __privmethod(self):
        print("I am a private method!")

a = hi()
a.method()
a.__privmethod()
print(a.__var)