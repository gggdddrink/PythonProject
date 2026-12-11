"""
综合应用
"""
import random

player = int(input('请出拳（0--石头；1--剪刀，2--布）：'))
computer = random.randint(0,2)
player_S = ''
computer_S = ''

if player < 0:
    print(f'错误，请勿输入小于0的数字')

flag = True if int(player) > 2 else False
player = int(player) % 3
if int(player) == 0:
    player_S = '石头'
elif int(player) == 1:
    player_S = '剪刀'
else:
    player_S = '布'

if computer ==  0:
    computer_S = '石头'
elif computer == 1:
    computer_S = '剪刀'
else:
    computer_S = '布'

if int(player) == int(computer):
    print(f'电脑出{computer_S},玩家出{player_S},平局')
elif ( int(player) + 1 ) % 3 == int(computer):
    print(f'电脑出{computer_S},玩家出{player_S},玩家获胜')
else:
    print(f'电脑出{computer_S},玩家出{player_S},玩家失败')

if flag:
    print(f'输入不合规，已经调整')
else:
    print(f'输入合规')
