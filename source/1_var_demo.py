import math
from email.policy import default

# 字符串
name= "tianjing"
lesson = "python"

# 字符串拼接
welcome_string = f"Welcome {name} to study {lesson}!"

print(welcome_string)

print("总字数:" + str(len(welcome_string)))

# 数字
math_score = 100
eng_score = 99
chinese_score = 100

total_score  = math_score + eng_score + chinese_score

avg_score = total_score / 3
print(avg_score)

rnd_avg_score = round(avg_score, 2)
print(rnd_avg_score)


trunc_value = math.trunc(rnd_avg_score)
print(trunc_value)
floor_value =  math.floor(rnd_avg_score)
print(floor_value)
ceil_value = math.ceil(rnd_avg_score)
print(ceil_value)

# 布尔值
default_status = True
print(default_status)

# None类型
unknown_status = None
print(unknown_status)

#List

name_list = ["张三","李四"]
print(name_list)

name_list.append("小田")
print(name_list)

print(len(name_list))

name_list.insert(1,"小黄")
print(name_list)

name_list.sort()
print(name_list)

#遍历List

for name in name_list:
    if name.startswith("小"):
        print(name)
    if name.__contains__("张"):
        break


#数值List
numbers = []

for number in range(1,11):
    numbers.append(number)
print(numbers)

for number in numbers:
    if number % 2 == 0:
        print(number)

avg_number = sum(numbers) / len(numbers)

print(avg_number)

# not and or

#字典，元组

#联系人字典
contracts = {"张三":13600000000,"李四":138000000000}

if not "小田" in contracts:
    contracts["小田"] = 13900000000
print(contracts)

#元组

contract_key = (1,"小田")

#遍历字典

for contract in contracts.items():
    print(contract)


for contract_key in contracts.keys():
    print(contract_key)


for contract_value in contracts.values():
    print(contract_value)

#遍历字典，给每个人展示自己的电话号码信息

display_msg = "Hello "+ "{0},"+"你的电话号码是：{1}!"

for name,tel in contracts.items():
    print(display_msg.format(name,tel))

# input

user_age = input("Please input your age: ")
try:
    user_age = int(user_age)
    print("You age is:"+str(user_age))
except ValueError:
    print("请输出整数！")

#while
user_input = input("请输入你想要的商品: ")
while user_input != "quit":
      print(user_input)
      user_input = input("请输入你想要的商品: ")


