
"""
w = write
r = read
a = append
x = create

"""

try:
    file = open("name.txt")
    #print(file.read())
    #print(file.read(4))
    #print(file.readline())

    for line in file:
        print(line)

except FileNotFoundError:
    print("File not found")

except Exception as error:
    print(f"an error accured {error}")
    
finally:
    file.close()