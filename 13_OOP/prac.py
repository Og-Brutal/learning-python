class mydescripter:
    def __get__(self,instance,owner):
        print("in getter")
    
    def __set__(self,instance,owner):
        print('in setter')


class myClass:
    x=mydescripter()

a=myClass()
print(a.x)
a.x=10