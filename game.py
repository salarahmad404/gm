class Employ:
# initializing constructor
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary
        # deleting distructoer
    def __del__(self):
        print("Destructor called, Employ deleted.")

obj = Employ("John", 30, 50000)
del obj