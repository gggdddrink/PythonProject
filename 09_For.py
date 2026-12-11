"""
For 循环
"""
str1 = input('Enter a string: ')
for i in str1:
    if i == 'e' or i == 'E':
        print('遇到e，退出执行')
        break
    if i == 'c' or i == 'C':
        print('遇到c，继续循环')
        continue
    print(i)
else:
    print('程序正常执行')