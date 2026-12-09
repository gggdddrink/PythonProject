"""
格式化输出
"""

name = 'TOM'
age = 20
weight = 65.25
stud_ID = 12
print('姓名是%s' % name)
print('姓名是%s，年龄%u，体重%.1f公斤，学号是%03d' % (name,age,weight,stud_ID))

print(f'姓名是{name}，年龄{age}，体重{weight}公斤，学号是{stud_ID}',end='\t')

print(f'姓名是{name}，\n年龄{age}，\t体重{weight}公斤，学号是{stud_ID}')
