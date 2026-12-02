class Vehicle:

    def __init__(self, name, max_speed, milaege):

        self.name = name
        self.max_speed = max_speed
        self.milaege = milaege

modelX = Vehicle ("BMW",240, 10)
modelY = Vehicle ("Audi",220, 10)

print("\nModel Name: ", modelX.name)
print("Model Max Speed:",modelX.max_speed)
print("Model Milaege: ", modelX.milaege)

print("\nModel Name: ", modelY.name)
print("Model Max Speed:",modelY.max_speed)
print("Model Milaege: ", modelY.milaege)
