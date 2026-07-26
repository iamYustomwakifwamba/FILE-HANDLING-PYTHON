import os


# if not os.path.exists('cities.txt'):
#     file = open('cities.txt', 'x')
#     file.close()
# else:
#     print('file is aleardy exists')

try:
    file = open('test.txt', 'x')
    file.close()
except FileExistsError:
    print('This file existis')