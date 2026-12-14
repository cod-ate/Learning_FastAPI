import time

# synchronous program
def a():
    print('a-1')
    time.sleep(2)
    print('a-2')

def b():
    print('b-1')
    time.sleep(2)
    print('b-2')

def c():
    print('c-1')
    time.sleep(2)
    print('c-2')

a();b();c()
print(time.time)