

import os

# if os.path.exists('new.txt'):
#     os.remove('new.txt')
# else:
#     print('file does not exist')

try:
    os.remove('test.txt')
    print('file deleted')
except FileNotFoundError:
    print('file not exist')
