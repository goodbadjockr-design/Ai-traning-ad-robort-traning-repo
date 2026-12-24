# 07 - OOP (Object Oriented Programming)

OOP matlab code ko asal duniya ki cheezon jaise banana.

## Class aur Object
Class = naksha (blueprint). Object = us nakshe se bani asal cheez.
```python
class Student:
    def __init__(self, naam, marks):
        self.naam = naam
        self.marks = marks
    def result(self):
        return "Pass" if self.marks >= 33 else "Fail"

bittu = Student("Bittu", 80)   # object
print(bittu.naam, bittu.result())  # Bittu Pass
```

## 4 bade rule
1. **Encapsulation** - data chhupana, sirf method se badalna. Bank balance seedha koi na badle.
2. **Inheritance** - baccha class maa-baap class ki cheezein le leti hai.
```python
class Animal:
    def awaz(self): return "..."
class Kutta(Animal):
    def awaz(self): return "Bhow bhow"
```
3. **Polymorphism** - ek naam, alag kaam. `awaz()` har janwar ki alag.
4. **Abstraction** - andar ka mushkil kaam chhupana, sirf button dikhana. Car chalane ko engine samajhna zaruri nahi.

## Kab use karein?
Bada app, bahut saari milti-julti cheezein (user, product, order) ho tab OOP best hai.

## Practice
1. `Mobile` class banao: brand, price, `detail()` method.
2. `Student` se `Topper` class inherit karo.
