"""
办公室分配
"""
import random

list_Teachers = ['老师1A','老师2B','老师3C','老师4D','老师5E','老师6F','老师7G','老师8H']
list_Offices = []
i=0
while i<3:
    i = i + 1
    list_Offices.append([])

i=0
while i<len(list_Teachers):
    int_office = random.randint(0,2)
    list_Offices[int_office].append(list_Teachers[i])
    i = i + 1

i=0
for j in list_Offices:
    i = i + 1
    print(f'办公室{i}的人数为{len(j)},人员情况为：',end='')
    for k in j:
        print(f'{k} ',end='')
    print('')
