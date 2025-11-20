class peacock:
    species = 'bird'
    def __init__(self, name, age):
        self.age = age
        self.name = name
p1 = peacock('cherry', 5)
p2 = peacock('wookong', 6)
print(p2.species, p1.species)
print(p2.name, p1.name)