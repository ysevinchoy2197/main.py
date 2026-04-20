#17-misol
class AgeCheck:
    def __init__(self, age):
        self.age = age

    def is_adult(self):
        if self.age >= 18:
            return "Voyaga yetgan"
        else:
            return "Voyaga yetmagan"



a = AgeCheck(20)
print(a.is_adult())


#18-misol
class AgeCheck:
    def __init__(self, age):
        self.age = age

    def is_adult(self):
        if self.age >= 18:
            return "Voyaga yetgan"
        else:
            return "Voyaga yetmagan"

#19-misol
class Interner:
    def __init__(self, is_connected):
        self.is_connected = is_connected

    def status(self):
        if self.is_connected == True:

            return "Internet bor"
        elif self.is_connected == False:

            return "Internet yo'q"

i1 = Interner(True)
print(i1.is_connected)
