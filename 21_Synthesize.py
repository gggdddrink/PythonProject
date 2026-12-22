"""
学员管理系统
"""
from operator import indexOf


def function_print():
    print('********************'   
          '\n*欢迎来到学员管理系统! *'
          '\n*     1=添加学员    *'
          '\n*     2=删除学员    *'
          '\n*     3=修改学员    *'
          '\n*     4=查询学员    *'
          '\n*     5=查询所有    *' 
          '\n*     6=退出系统    *'
          '\n********************')
    a = int(input('输入想要进行的操作序号：'))
    return a

def add_stu():
    while True:
        flag = True
        no     = input('输入学号：')
        if no == 'Exit':
            print('退出成功~\n')
            break
        for i in class_info:
            if i['no'] == no:
                print('学员已经存在，请重新输入,或者输入Exit退出:')
                flag = False

        if flag == True:
            name = input('输入姓名：')
            gender = input('输入性别：')
            class_info.append({'no':no, 'name':name, 'gender':gender})
            print('添加成功~\n')
            break

def del_stu():
    while True:
        no     = input('输入需要删除学员对应学号：')
        if no == 'Exit':
            print('退出成功~\n')
            return

        for i in class_info:
            if i['no'] == no:
                class_info.remove(i)
                print(f'删除成功：学号:{i['no']}，姓名：{i['name']}，性别:{i['gender']}')
                return
        else:
            print('学员不存在，请重新输入,或者输入Exit退出:')


def mod_stu():
    while True:
        no     = input('输入学号：')
        if no == 'Exit':
            print('退出成功~\n')
            return
        for i in class_info:
            if i['no'] == no:
                name = input(f'输入新姓名：(原姓名：{i['name']})')
                gender = input(f'输入性别：(原性别：{i['gender']})')
                i['name'] = name
                i['gender'] = gender
                print(f'修改成功：学号:{i['no']}，姓名：{i['name']}，性别:{i['gender']}')
                return
        else:
            print('学员不存在，请重新输入,或者输入Exit退出:')

def dis_stu():
    while True:
        no     = input('输入学号：')
        if no == 'Exit':
            print('退出成功~\n')
            return
        for i in class_info:
            if i['no'] == no:
                print(f'学号:{i['no']}，姓名：{i['name']}，性别:{i['gender']}')
                return
        else:
            print('学员不存在，请重新输入,或者输入Exit退出:')

def dis_all():
    while True:
        for i in class_info:
            print(f'学号:{i['no']}，姓名：{i['name']}，性别:{i['gender']}')
        return

class_info = []
stu_info   = {}

while True:
    user_input = function_print()
    if 0< user_input <= 5:
        if user_input == 1:
            add_stu()
        if user_input == 2:
            del_stu()
        if user_input == 3:
            mod_stu()
        if user_input == 4:
            dis_stu()
        if user_input == 5:
            dis_all()
    else:
        print('退出成功~')
        break

