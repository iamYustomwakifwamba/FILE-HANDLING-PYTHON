
file = open("countries.txt", "a")
file.write("Kenya\n")
file.close()


file = open("countries.txt")
print(file.read())
file.close()