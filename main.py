from pyscript import display, document

# Object-Oriented Programming

class Car:
    def __init__(self, brand, color, model, type):
        self.brand = brand
        self.color = color
        self.model = model
        self.type = type

    def honk(self):
        display('Beep ' * 3, target='output')

# Cars
car1 = Car('Mitsubishi', 'Navy Blue', 'Lancer', 'Sedan')
car1.honk()

car2 = Car('Tesla', 'Pink', 'Model Y', 'EV')

display(f"Mergal's car is a {car1.brand}. The color is {car1.color}.", target='output')
display(f"Macabago's car is a {car2.brand}. The color is {car2.color}.", target='output')

class Lexus(Car):
    pass

car3 = Lexus('Lexus', 'Gray', 'LM', 'Van')
car3.honk()

display(f"Law's car is a {car3.brand}. The color is {car3.color}.", target='output')

# Dog Class
class Dog:
    def __init__(self, name, age, color, breed):
        self.name = name
        self.age = age
        self.color = color
        self.breed = breed

# Dogs
dog1 = Dog('Luna', 6, 'White', 'Chowchow')
dog2 = Dog('Ollie', 7, 'Black', 'Maltese')

class Guard(Dog):
    pass

class Home(Dog):
    pass

dog3 = Guard('Summer', 8, 'Brown', 'Pomeranian')
dog4 = Home('Jacob', 9, 'Brown', 'Shih Tzu')

display(f'Dog one is {dog1.name}, {dog1.age}, {dog1.color}, and a {dog1.breed}.', target='output')
display(f'Dog two is {dog2.name}, {dog2.age}, {dog2.color}, and a {dog2.breed}.', target='output')
display(f'Dog three is {dog3.name}, {dog3.age}, {dog3.color}, and a {dog3.breed}.', target='output')
display(f'Dog four is {dog4.name}, {dog4.age}, {dog4.color}, and a {dog4.breed}.', target='output')


def dog_information(e):
    document.getElementById('output').innerHTML = ''

    name = document.getElementById('one').value
    age = int(document.getElementById('two').value)
    color = document.getElementById('three').value
    breed = document.getElementById('four').value

    display(f'Dog is {name}, {age}, {color}, and a {breed}.', target='output')

