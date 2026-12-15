"""
数据类型公共操作
"""

str1 = 'aa'
str2 = 'bb'

lst1 = ['cc','dd']
lst2 = ['ee','ff']

tuple1 = ('gg','hh','ii')
tuple2 = ('jj','kk','ll')

dict1 = {'name': '坤坤','sex':'男','age':28}
dict2 = {'爱好': '篮球'}

col1 = {"mm","nn",'oo'}
col2 = {"aa","bb","cc"}

print(f'\n字符串{str1}+{str2}的结果为：{str1+str2}')
print(f'\n列表{lst1}+{lst2}的结果为：{lst1+lst2}')
print(f'\n元组{tuple1}+{tuple2}的结果为：{tuple1+tuple2}')


print(f'\n\n字符串{str1}*2的结果为：{str1*2}')
print(f'\n列表{lst1}*2的结果为：{lst1*2}')
print(f'\n元组{tuple1}*2的结果为：{tuple1*2}\n')

print('a' in str1)
print('cc' in lst1)
print('gg' in tuple1)
print('name' in dict1.keys())
print('坤坤' in dict1.values())
print('mm' in col1)

print(f'\n\n字符串{str1}长度为{len(str1)}')
print(f'\n列表{lst1}长度为{len(lst1)}')
print(f'\n元组{tuple1}长度为{len(tuple1)}')
print(f'\n字典{dict1}长度为{len(dict1)}')
print(f'\n集合{col1}长度为{len(col1)}')

del lst1[0]
del dict1['name']

print(f'\n\n列表删掉首对象为{lst1}')
print(f'\n列表{lst2}最大值为{max(lst2)}')
print(f'\n字典删掉首对象为{dict1}')


print(f'\n\nRange的用法：',end='')
list3=[]
for i in range(1,9,1):
    print(f'{i}',end='')
    list3.append(i)

print(f'\nenumerate的用法：',end='')
for i in enumerate(list3,start=0):
    print(f'{i}',end='')

print(f'\n\n将{str1}转换为列表为：{list(str1)}', end='')
print(f'\n\n将{list3}转换为元组为：{tuple(list3)}', end='')
print(f'\n\n将{list3}转换为集合为：{set(list3)}', end='')