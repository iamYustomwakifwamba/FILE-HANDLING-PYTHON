

with open('cities.txt') as file:
    content = file.read()

with open('countries.txt', 'w') as file:
    file.write(content)
    
    