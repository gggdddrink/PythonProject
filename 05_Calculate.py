"""
运算符
"""
print('算术运算符：')
print(1+1)
print(1+1.1)
print(2*0.3)
print(5/2)
print(9//2)
print(9%6)
print(2**3)
print()

num1,float1,str1 = 10,0.5,'运算符'
print(num1)
print(float1)
print(str1)
print()

num1 = float1 = 10
print(num1)
print(float1)

print()
num1+= float1
print(num1)

num1-= float1 + 1
print(num1)

print('比较运算符：')
num5 = 1
num6 = 2
print(num5>num6)
print(num5<num6)
print(num5==num6)
print(num5!=num6)

print('逻辑运算符：')
num7 = 8
num8 = 2
if num7 < num8:
    print(f'{num7} < {num8}')
elif num7 == num8:
    print(f'{num7} = {num8}')
else:
    print(f'{num7} > {num8}')

print('数字逻辑运算符：')
print(0 and 1)
print(1 or 0)