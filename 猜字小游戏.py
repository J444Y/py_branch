print("这是一个猜数字的小游戏，你有无数次机会，每次才玩会提醒你猜大了或者是小了。")
name = str(input("请输入你的姓名（有惊喜）"))
print("下面你可以猜了。")
import random
num = random.randint(1,100)
count = 0
flag = True
while flag:
    guss_num = int(input("请输入一个数字:"))
    count += 1
    if guss_num == num:
        print(f"你猜对了。祝{name}在新的一年里天天开心，事事如意。")
        flag = False
    else:
        if guss_num > num:
            print("你猜大了。")
        else:
            print("你猜小了。")
print(f"你猜了{count}次。祝{name}在新的一年有{count}00次好运。")