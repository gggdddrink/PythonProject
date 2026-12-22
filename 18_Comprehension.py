"""
推导式
"""

print(f'列表推导式')
list1 = [i for i in range(10)]
print(f'顺序整数序列：{list1}')

list1 = [i for i in range(0,10,2)]
print(f'顺序偶数序列：{list1}')

list1 = [i for i in range(0,10) if i%3==0]
print(f'顺序3倍数序列：{list1}')

list1 = [(i,j) for i in range(1,4) for j in range(1,3)]
print(f'顺序元组序列：{list1}')

print(f'\n字典推导式')
dir1 = {i:i**2 for i in range(1,4)}
print(f'平方字典序列：{dir1}')

list2 = ["name","sex","age"]
list3 = ["坤坤","男","28"]
dir1 = {list2[i]:list3[i] for i in range(len(list2)) }
print(f'合并{list2}和{list3}为字典的结果为:{dir1}')

counts = {'MBP': 268, 'HP': 125, 'DELL': 201, 'Lenovo': 199, 'acer': 99}
print(f'提取{counts}中value大于200的结果为：')
counts1 = {i:counts[i] for i in counts.keys() if counts[i]>200}
print('counts1:', counts1)
counts2 = {i:j for i,j in counts.items() if j>100}
print(f'提取{counts}中value大于100的结果为：')
print('counts2:', counts2)

print(f'\n集合推导式')
set1 = {i**2 for i in range(1,10) if i%2==0}
print(f'集合：{set1}')