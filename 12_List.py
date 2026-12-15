"""
列表
"""
from operator import index

name_List = ['坤坤','花泽泪','牢大']

name_Input = input('输入一个名字：'
                   )
i = 0

if name_Input in name_List:
    print(f"{name_Input}同学存在于列表，在第{name_List.index(name_Input) + 1}位")
else:
    print(f"{name_Input}同学不存在于列表，追加到列表结尾")
    name_List.append(name_Input)

print(f"有{len(name_List)}位同学")
while i < len(name_List):
    print(f"第{i+1}位同学为：{name_List[i]}")
    i += 1

name_List2 = ['奶龙','咕咕嘎嘎']
name_List.append(name_List2)
print(f'整体追加两位同学后的结果为:{name_List}')

for i in range(len(name_List[name_List.index(name_List2)])):
    print(f'追加的子列表为：{name_List[name_List.index(name_List2)][i]}同学')
del name_List[name_List.index(name_List2)]

name_List.extend(name_List2)
print(f'单独追加两位同学后的结果为:{name_List}')

print(f'删除最后一位同学{name_List.pop()}后的结果为:{name_List}')

name_List.remove(name_List2[0])
print(f'删除最后的{name_List2[0]}同学后的结果为:{name_List}')

name_List.insert(1,'捞马')
print(f'追加捞马同学到第二位后的结果为:{name_List}')


i = 0
while i < len(name_List):
    name_List[i] = name_List[i] + '同学'
    i += 1
print(f'追加同学称呼后的结果为:{name_List}')

name_List.reverse()
print(f'转置列表后的结果为:{name_List}')

name_List.reverse()
name_List.sort(reverse=False)
print(f'排序列表后的结果为:{name_List}')

name_List2 = name_List.copy()
name_List.clear()
print(f'清空后列表结果为:{name_List}')
print(f'备份的列表结果为:{name_List2}')