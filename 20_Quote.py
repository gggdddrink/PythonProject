"""
引用
"""
def add1_int(arg):
    arg = int(arg) + 1
    return arg
def add60_list(arg):
    arg = arg.append(60)
    return arg

a = 1
b = a
print(f'对于整型')
print(f'b=a之后')
print(f'a的值为：{a}，内存地址为：{id(a)}')
print(f'b的值为：{b},内存地址为：{id(b)}')
a = a+1
print(f'a=a+1之后')
print(f'a的值为：{a}，内存地址为：{id(a)}')
print(f'b的值为：{b},内存地址为：{id(b)}')
b = 2
print(f'b=2之后')
print(f'a的值为：{a}，内存地址为：{id(a)}')
print(f'b的值为：{b},内存地址为：{id(b)}')
print(f'b传入函数+1之后')
add1_int(b)
print(f'a的值为：{a}，内存地址为：{id(a)}')
print(f'b的值为：{b},内存地址为：{id(b)}')


c = [10,20]
d = c
print(f'\n对于列表')
print(f'd=c之后')
print(f'd的值为：{d}，内存地址为：{id(d)}')
print(f'c的值为：{c},内存地址为：{id(c)}')
c.append(30)
print(f'c添加30之后')
print(f'd的值为：{d}，内存地址为：{id(c)}')
print(f'c的值为：{c},内存地址为：{id(c)}')
d.remove(20)
print(f'd删去20之后')
print(f'd的值为：{d}，内存地址为：{id(d)}')
print(f'c的值为：{c},内存地址为：{id(c)}')
print(f'd传入函数添加60之后')
add60_list(d)
print(f'c的值为：{c},内存地址为：{id(c)}')
print(f'd的值为：{d}，内存地址为：{id(d)}')
