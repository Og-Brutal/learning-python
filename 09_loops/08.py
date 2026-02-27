import time
list=[1,1,2,3,4]
unique=True
for num in list:
    if(list.count(num)!=1):
        print("ununique number : ",num)
        unique=False
        break
if(unique):
    print("list is unique",list)
else:
    print("not unique",list)
    
print(time.time())
print(time.ctime())