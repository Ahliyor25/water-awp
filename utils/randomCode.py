import random

def randomCode(length):
    return ''.join(random.choice('0123456789') for i in range(length))

