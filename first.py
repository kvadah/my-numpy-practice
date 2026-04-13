import math
import time
numbers = [1, 4, 9, 16, 25]
squares = [i*i for i in numbers]
print(squares)
roots = [math.sqrt(i) for i in numbers]
print(roots)

# print("Enter a sentence")
#sentence = str(input())
#counter ={}
#words= sentence.split()
#
#for word in words:
#    if word in counter:
#        counter[word]+=1
#    else:
#        counter[word]=1  
#
#print(counter)
def sec_func (name,func):
    return func(name)
def greet(name):
    print(f"hello {name}")

sec_func("khalid",greet)


def logger(func):
    def wrapper():
        start =time.time()
        print("func started ")
        func()
        print("func ended")
        end =time.time()
        print(start-end)
    return wrapper
@logger
def train():
    print("trainning....")


train()

names =['khalid','wamisho','naol','yabtse']
enum= enumerate(names,start=100)
for index,name in enum:
    print(f"index: {index} {name}")

readings = [10.2, -999, 12.5, 14.1, -999, 18.0]
valid_readings = [r for r in readings if r!=-999]
print(readings)
print(valid_readings)


data =[1,2,3,4,5,6,'kalid',8,9,10,11,12,13,14,15,16,17,18,19,20]
train_set=data[:9]
print(train_set)
logs = [
    {"sensor_id": 1, "value": 22.5, "status": "ok"},
    {"sensor_id": 2, "value": None, "status": "error"},
    {"sensor_id": 3, "value": 19.8, "status": "ok"},
    {"sensor_id": 4, "value": 35.2, "status": "ok"},
    {"sensor_id": 5, "value": 15.0, "status": "error"},
]
cleaned_data =[ log["value"] for log in logs if log["status"]=="ok" ]
print(cleaned_data)


class Robot:
    def __init__(self,model):
        self.name="Robo"
        self.battrry=0
        self.charged=False
        self.model =model
    def charge(self):
        self.battery=100
        self.charged=True
    def move(self):
        self.battery-=10
        print("moving...")
    def __str__(self):
        return f"name: {self.name}, model = {self.model} "
robo2=Robot("y200")
robo2.charge()
print(robo2)
print(robo2.charged)
robo2.move()
robo2.move()
print(robo2.battery)


