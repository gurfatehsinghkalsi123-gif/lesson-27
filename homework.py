class Dog:
    species1 = 'pug'
    species2 = 'english bulldog'
    species3 = 'doberman'

    def __init__(self, name, age, species):
        self.age = age
        self.name = name
        self.species = species


dog1 = Dog('simbha', 7, "doberman")
dog2 = Dog('siltan', 6, "english bulldog")
dog3 = Dog('rocky', 4, "pug")
dog4 = Dog('tiger', 5, "doberman")
dog5 = Dog('snow', 3, "english bulldog")
dog6 = Dog('max', 2, "pug")

print(dog1.name, dog1.age, dog1.species)
print(dog2.name, dog2.age, dog2.species)
print(dog3.name, dog3.age, dog3.species)
print(dog4.name, dog4.age, dog4.species)
print(dog5.name, dog5.age, dog5.species)
print(dog6.name, dog6.age, dog6.species)
