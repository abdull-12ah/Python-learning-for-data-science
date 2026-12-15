import time 
name=input("enter your name")
name=name.capitalize()
print(name)
present_time=time.strftime("%H:%M:%S")
hour=int(time.strftime("%H"))
if(12<=hour<=13):
    print(f"good morning,{name},its time to:{hour}")
    print("thank you sir its time to work and breakfast")
elif(18<=hour<=19):
    print(f"good evening,{name},its time to,{hour}")
    print("thank your sir its time to lunch")
else:
    print(f"good night ,{name},its time to rest:{present_time}")
    print("good night sir its time to sleep and rest")
