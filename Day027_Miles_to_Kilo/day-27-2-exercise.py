def add(*args):
    # prints as a tuple
    print(args[4])
    nm = 0
    for n in args:
        nm += n
    return nm

# print(add(4,5,4,5,4,5,4,5))

def calculate(n, **kwargs):
    # prints as a 'keyword:value' dictionary
    print(kwargs)
    # for key, value in kwargs.items():
    #     print(key)
    #     print(value)
    n += kwargs['add']
    n *= kwargs['multiply']
    # print(kwargs["add"])
    print(n)



calculate(2, add=3, multiply=5)

# calculate()

class Car:

    def __init__(self, **kw):
        # self.make = kw["make"]
        self.make = kw.get("make")
        # self.model = kw["model"]
        self.model = kw.get("model")

        self.color = kw.get('color')
        self.seats = kw.get('seats')
        

# my_car = Car(make='Nissan', model="GT-R")
my_car = Car(make='Nissan', model="Skyline")

print(my_car.model)
