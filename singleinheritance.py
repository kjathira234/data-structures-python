class animal:
    def sound(self):
        print("Each animal will make different sound")
class dog(animal):
    def bark(self):
        print("Dog will bark")
ob1 = animal()
print(ob1.sound())  
obj2 = dog()
print(obj2.sound())
print(obj2.bark())              