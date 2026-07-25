
file = open("cities.txt", "w")
file.write("Mbeya\n")
file.close()

file = open("cities.txt")
print(file.read())
file.close()
