def foo1():
    print('this is foo1')

def foo2():
    print('this is foo2')

def foo3():
    print('this is foo3')

print(f'模块名字: {__name__}')
# foo1()
# foo2()
# foo3()

if __name__=='__main__':
    print('yes,I am main file')