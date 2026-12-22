"""
函数
"""
def add_int(a,b):
    """
    求和函数
    :param a:数字a
    :param b:数字b
    :return:和
    """
    global int1
    int1 = int1 + 1
    print(f'输入的int1变为加1后的值为{int1},int2为{int2}')
    return a+b

def multiply_ab(c,d):
    """
    计算(a+b)平方
    :param c:数字a
    :param d:数字b
    :return:(a+b)平方
    """
    return add_int(c,d)**2

def print_info(name,age,gender,hobby='打篮球',*args,**kwargs):
    for k,v in kwargs.items():
        print(f'{k}:{v}',end='')
    for i in range(len(args)):
        print(f'{args[i]}',end='')
    print(f'姓名为：{name}，年龄为：{age}，性别是：{gender}，爱好是：{hobby}')

def return_list():
    return ['a','b']
def return_tuple():
    return 'a','b'
def return_dict():
    return {'a':1,'b':2}

def swap_ab(a,b):
    a,b = b,a
    return a,b

def print_recursion(x):
    """
    递归打印乘法表
    :param x: 层数
    :return: 0
    """
    if x < 1:
        return
    print_recursion(x-1)
    for y in range(1,x+1):
        if y == x:
            print(f"{y:02d}*{int(x):02d}={y * x:02d}",)
        else:
            print(f"{y:02d}*{str(x).zfill(2)}={y * x:02d}", end='\t')


int1 = int(input(f'输入数字1:'))
int2 = int(input(f'输入数字2:'))

print(f'计算a+b结果为：{add_int(int1,int2)}')
print(f'计算(a+b)平方结果为：{multiply_ab(int1,int2)}\n')


char1,char2 = return_tuple()
print(f'\n列表：{return_list()},拆包：{char1},{char2}')
print(f'元组：{return_tuple()}')
char1,char2 = return_dict()
print(f'字典：{return_dict()},拆包：{return_dict()[char1]},{return_dict()[char2]}')

print(f'\n默认函数关键字，缺省参数:')
print_info('坤坤',gender='男',age=28,hobby='dd')
print(f'\n包裹位置函数关键字，缺省参数:')
print_info('坤坤',28,'男','唱,跳,RAP，篮球，Music','练习时长','两年半','的个人练习生，')
print(f'\n包裹关键字函数关键字，缺省参数:')
print_info('坤坤',28,'男','唱,跳,RAP，篮球，Music','练习时长','两年半','的个人练习生，',leadin="大家好,我是")


swap_ab(int1,int2)
print(f'\n交换数字1，2的值，数字1:{int1}，数字2：{int2}')

print("\n函数帮助:")
help(add_int)
help(multiply_ab)

print(f'\n打印{int1}层乘法表：')
print_recursion(int1)
