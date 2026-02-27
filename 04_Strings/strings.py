# name='wahab'
# print("""hello ${name}
# world""")

# the minus number in slicing at hoping  means move backward not circular movement allwoed therfor when you give one positive and one negitve number with hoping - empty string happen 
# main thing is that no circular movement is allowed
# giving minus index is reverse indexing with -1 as last index 
numberString='123456789'
print(numberString);
print(numberString[:]);
print(numberString[2:]);
print(numberString[:6]);
print(numberString[1:5]);
print(numberString[1:5:2]);
print(numberString[::-1]);
print(numberString[-2])
print(numberString[-3::-1])
print(numberString[3:0:-1])
print(numberString[3:0:1])
print(numberString[-3:])


newstr='chai kese hi'
print(id(newstr),newstr)
print(newstr.lower())
print(newstr.upper())
n2=newstr;
newstr=newstr.capitalize()
print(newstr)
print(id(newstr),newstr)
print(n2,id(n2))

data='        abdul-wahab         '
print(data.strip())



chai2='masla chai'
arr=chai2.split(' ')
print(arr)
for i in (0,1):
    print(i)
    if(arr[i]=='masla'):
        arr[i]='ginger'

print(arr)
chai2='-'.join(arr)
print(chai2)





# clean way to do this

chai3='lemon chai chai chai chai'
print(chai3)
print(chai3.replace('lemon','ginger'))


#find method

print(chai3.find('chai'))
print(chai3.count('chai'))

#formatting
product_type='car'
productNumber=2
order='i have ordered {} {} products'
print(order.format(productNumber,product_type))


print("he said,\"he is a good boy\"")


#suppose you have to get path of somthing in windows then using simple string you will error
path="c:\\nhome\\npwd"
path2="d:\home\wahab"
print(path)
print(path2)
#means whenever you havae to you use and \n like \t then you should use \before them for not seeing imbeguity or error and not write \at the end of string because it escape out and give error

name='wahab'
print(name[-1:-3:-1])
print(name[1])

str='kese ho  geee bae'

if 'bae' in str:
    print('bae is present in str')