"""
索引
"""
str1 = input('''输入字符串：''')

print(str1[0])
print(str1[1])
print(str1[2])
print(str1[0:4:2])
print(str1[-1:0:-1])
print(str1[0:-1:1])

str2 = '字\'\"符串'
print(str2)
str2 = ('字符'
        '串')
print(str2)
str2 = ("字符"
        "串")
print(str2)
str2 = """字
符串"""
print(str2)