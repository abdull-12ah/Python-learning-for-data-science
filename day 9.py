a=int(input("Enter your age:"))
print("your age is:",a)
#conditional opetrator
# >,<,<=,>=,==,!=
# print(a>18)
print(a>=18)
print(a==18)
print(a!=18)
if(a>18):
    print("abdullah can drive drive")
else:
    print("abdullah cannot drive")
if(a>18):
    print("yes")
else:
    print("no")
print("right")
appleprice=210
budget=200
if(appleprice<=budget):
    print("sir please add 1 kg apple in the basket")
else:
    print("do not add 1 kg apple in the basket")
appleprice =10
budget=200
if(budget-appleprice>50):
    print("add 1 kg apple in the cart")
elif(budget-appleprice>70):
    print("okyy !you can buy the apple")
else:
    print("do not add apple in the cart")
num=int(input("enter the value of num:"))
if(num<0):
    print("number is negative")
elif(num==0):
    print('number is zero')
elif(num==999):
    print("the number is special if the value is 999")
else:
    print("number is positive")
num=18
if(num<0):
    print("number is negative")
elif(num>0):
    if(num<=0):
        print("number is beteen 1-10")
    elif(num>0):
        print("numbe is between 10 and 20")
    else:
        print("number is greater then 20")
else:
    print("number is zero")
