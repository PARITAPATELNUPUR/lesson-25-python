class Dog:
    breed = "dog"

    def __init__(self, name, age):
        self.name = name
        self.age = age

blue = Dog("Blue", 12)
pinky = Dog("Pinky", 12)

print("Blue is {}".format(blue.breed))
print("Pinky is also {}".format(pinky.breed))

print("{} is {} years old".format(blue.name, blue.age))
print("{} is also {} years old".format(pinky.name, pinky.age))