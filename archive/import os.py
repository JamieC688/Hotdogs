import os

folder = os.path.dirname(__file__)
filepath = os.path.join(folder, "Hotdogs.txt")

with open(filepath, "r") as file:
    data = file.read()

print(data)
