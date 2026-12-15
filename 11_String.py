"""
字符串操作
"""

str1 = input('输入一个字符串：')
if str1.isalpha():
    print('字符串都是由字母组成')
if str1.isdigit():
    print('字符串都是由数字组成')
if str1.isalnum():
    print('字符串是由数字或者字母组成')

if str1.find('OK',0,)>=0:
    print(f'包含OK字符,从第{str1.index('OK')+1}个字符开始,出现了{str1.count('OK')}次')
    if str1.startswith('OK'):
        print('且以OK开始')
    str1 = str1.replace('OK','--')
    print(f'替换OK为--的结果为:{str1}')
    for str2 in str1.split('--'):
        print(f'分割结果为:{str2}')
    print(f'以_合并结果为：{'_'.join(str1.split('--'))}')
    print(f'将第一个单词转为大写结果：{str1.capitalize()}')
    print(f'将所有个单词转为大写结果：{str1.title()}')
    print(f'将所有单词转为大写结果：{str1.upper()}')
    print(f'将所有单词转为小写结果：{str1.lower()}')
    print(f'删除左侧空白字符结果为：{str1.lstrip()}')
    print(f'删除右侧空白字符结果为：{str1.rstrip()}')
    print(f'删除两侧空白字符结果为：{str1.strip()}')
    print(f'左对齐30位结果为：{str1.ljust(30,'.')}')
    print(f'右对齐30位结果为：{str1.rjust(30, '.')}')
    print(f'居中30位结果为：{str1.center(30, '.')}')
else:
    print('不包含OK')


