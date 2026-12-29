# Many Positional Arguments *args

def add(*n):
    total = 0
    for i in n:
        total +=i
    return total

print(add(3,4,5))

# Many keyword argument **kwargs

def calculate(n,**kwargs):
    print(kwargs)
    n+=kwargs['add']
    n *= kwargs['multiply']
    print(n)

calculate(2,add=3,multiply=5)


class Car:
    def __init__(self,**kwargs):
        self.make = kwargs.get("make")
        self.model = kwargs.get('model')


car = Car(make='Ford',model='Ranger')
print(car.make)