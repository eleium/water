def foo1():
    print(1)
    print(2)
    foo2()
    print(3)
    print(4)
    return f'结束'
    
def foo2():
    print(5)
    print(6)
    foo3()
    print(7)
    print(8)
    
def foo3():
    print('a')
    print('b')
    print('c')
    print('d')
    
print(foo1())