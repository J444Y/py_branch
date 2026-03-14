money = 5000000
name = str(input("请输入你的姓名："))
def find_money():
    print("------------查款余额--------------")
    print(f"{name}，你好，你的账户余额剩余：{money}元。")
def save_money():
    print("------------存款--------------")
    cun = float(input("请输入你的存款（元）："))
    print(f"{name}，你好，你存款{cun}元成功，你现在账户共{money + cun}元。")
def bring_money():
    print("------------取款--------------")
    qu = float(input("请输入你的取款（元）："))
    print(f"{name}，你好，你取款{qu}元成功，你现在账户剩余{money - qu}元。")
def leave():
    print("你已退出。")
    return "感谢使用"
def major():
    print("------------主菜单--------------")
    print(f"{name}，你好，欢迎来到银行，请选择你的操作：")
    print("查询余额\t【输入1】")
    print("存款\t\t【输入2】")
    print("取款\t\t【输入3】")
    print("退出\t\t【输入4】")
    result1 = work()
    return result1
def work():
    print("请输入你的选择：")
    i = int(input())
    if i == 1:
        find_money()
        print()
        return major()
    elif i == 2:
        save_money()
        print()
        return major()
    elif i == 3:
        bring_money()
        print()
        return major()
    elif i == 4:
        result = leave()
        print()
        return result
    else:
        print("请输入正确数字")
        print()
        return work()
print(major())