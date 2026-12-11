"""
循环
"""
from idlelib.util import wheel_event

times = int(input('输入循环次数：'))
timesLoop = 0
while timesLoop < times:
    timesLoop += 1
    if timesLoop == 2:
        print(f'while循环跳过第{timesLoop}次')
        continue

    if timesLoop == 10:
        print(f'while循环终止于第{timesLoop}次')
        break
    print(f'while循环第{timesLoop}次')
else:
    print(f'第一次打印结束')


timesLoop = 0
while timesLoop < times:
    timesLoop += 1
    i = 1
    while i <= timesLoop:
        print(f'{i:02d}*{timesLoop:02d}={timesLoop*i:02d}', end='\t')
        i += 1
    print(f'')
else:
    print(f'乘法表打印结束')