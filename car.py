class vehicle:
    def __init__(self, max_speed, milage):
        self.max_speed = max_speed
        self.milage = milage
modelX = vehicle(320, 15)
ModelAlpha = vehicle(480, 21)
print("the modelX has the maximum speed of", modelX.max_speed)
print("and the milage of", modelX.milage)

print("the modelAlpha has the maximum speed of", ModelAlpha.max_speed)
print("and the milage of", ModelAlpha.milage)