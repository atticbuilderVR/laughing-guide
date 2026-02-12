import random

class Person:
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight  # numeric (int or float)
        self.alive = True
        self.diabetes = True
    def check_weight(self):
        if self.weight > 200:
            print(f"{self.name} is overweight")
        else:
            print(f"{self.name} is healthy")

    def apply_random_eating(self):
        ran = random.randint(1, 100)
        if ran > 50:
            print(f"{self.name} wants 2500 burgers!")
            self.weight += 2500 * 0.5
            print(f"{self.name} is now {self.weight}")
        else:
            print(f"{self.name} is on a diet")
            self.weight -= 1000 * 0.5
            print(f"{self.name} is now {self.weight}")
        # After changing weight, report health
        if self.weight < 200:
            print(f"{self.name} is now healthy")
        else:
            print(f"{self.name} remains overweight")

    def __str__(self):
        return (f"Name: {self.name}, Weight: {self.weight}, "
                f"Alive: {self.alive}, Diabetes: {self.diabetes}")


caseoh = Person("Caseoh", 75000)
