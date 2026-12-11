"""
条件语句
"""

age: str = input('输入年龄')
if 18 < int(age) < 100:
    print(f'已经成年({age}岁)，可以上网')
elif 18 == int(age):
    print(f'刚好成年({age}岁)，可以上网')
else:
    if int(age) > 200:
        print(f'年龄输入有误')
    else:
        print(f'未成年({age}岁)，不可以上网')
