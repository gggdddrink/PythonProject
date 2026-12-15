"""
字典
"""
dict1 = {'name': '坤坤','sex':'男','age':28}
print(f'字典中所有的Key为:',end='')
for i in dict1.keys():
    print(f'{i}',end=' ')

print(f'\n字典中所有的Value为:',end='')
for i in dict1.values():
    print(f'{i}',end=' ')

print(f'\n字典中所有的Item为:',end='')
for i in dict1.items():
    print(f'{i}',end=' ')

print(f'\n字典中所有的键值对为:',end='')
for i,j in dict1.items():
    print(f'[键：{i}-值：{j}]',end=' ')

print(f'\n\n{dict1['name']}的数据为:{dict1}')
dict1['name'] = '坤坤太美'
dict1['爱好'] = '篮球'

print(f'修改姓名新增爱好:{dict1}')
del dict1['age']
print(f'清空年龄数据:{dict1},年龄现在为:{dict1.get('age','空')}')


dict2 = dict()
print(type(dict2))
dict2 = {}
print(type(dict2))