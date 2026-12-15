"""
元组,数据无法被修改
"""
from operator import index

t1 = (10,20,30,10,['aa','bb','cc'])
print(type(t1))

ind = 0

t1[4][1] = 'BB'

print(f'元组数据个数为：{len(t1)}',)
for i in t1:
    ind=ind+1
    print(f'元组第{ind}个数据为：{i}',end='\t')
    print(f'元组中{i}出现了：{t1.count(i)}次')

