"""
集合，无顺序，不支持索引，自动去重
"""
in_Input = int(input("输入查询的数："))

set1={10,20,50,40,30,60,10}
print(f'集合所有数据为：'.ljust(15)+f'{set1}')

set1.add(99)
print(f'\n增加数据99到集合结果为：'.ljust(13)+f'{set1}')

l1 = [66,55,22]
set1.update(l1)
print(f'\n增加数据数据序列{l1}到集合结果为：{set1}')

set1.remove(30)
print(f'\nremove数据30后，集合结果为：{set1}')
#set1.remove(30)
set1.discard(30)

print(f'\n随机删除数据{set1.pop()}后，集合结果为：{set1}')

if in_Input in set1:
    print(f'\n数据{in_Input}后，存在于集合中')

set4=set('aav sv sn hg nh n h nh g')
print(f'\n{set4}')

set2={}
print(f'\n{type(set2)}')
set3=set()
print(type(set3))
