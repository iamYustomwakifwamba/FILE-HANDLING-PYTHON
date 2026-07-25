
#Appending the file
file = open("names.txt", "a")
file.write("Aloyce\n")
#print(file.read())
file.close()

#Reading it
file = open("names.txt")
print(file.read())
file.close()