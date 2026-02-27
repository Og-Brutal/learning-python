n=int(input("Enter number"));
# range goes from 0 upto your number range(6)=0 to 6
# if  you write it like this range(1,6) =1 to 6
# last one is exclusive
# range(stop)
# range(start, stop)
# range(start, stop, step)

total_even_nums=0
for i in range(1,n+1):
    if(i%2==0):
        total_even_nums+=1
print(total_even_nums)

# range(5) → generates numbers one by one when needed

# Loop starts:
#  i = 0   ← generated on the fly
#  i = 1   ← generated on the fly
#  i = 2
#  i = 3
#  i = 4
# Loop ends
# if used in loop 


# but while doing list(range(6))
# it makes list at once mot lazily