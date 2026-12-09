"""
数据转换
"""
num1 = 1
str1 = '10'

print(type(float(num1)))
print(float(num1))
print(float(str1))

print(type(str(num1)))

list1 = [1,2,3,4,5,6]
print(tuple(list1))

tuple1 = (1,2,3,4,5,6)
print(list(tuple1))

str2 = '1'
str3 = '1.1'
str4 = '(100,200,300)'
str5 = '[100,200,300]'
print(type(eval(str2)))
print(type(eval(str3)))
print(type(eval(str4)))
print(type(eval(str5)))