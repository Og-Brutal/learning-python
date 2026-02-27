# try:
#     userAge = int(input("Enter a number : "))
# except ValueError:
#     print("value error occurs")
# else:
#     if userAge<13:
#         print('child')
#     elif userAge<20:
#         print('teenagers')
#     elif userAge<60:
#         print('adults')
#     else:
#         print('seniors')




# Q2

# age=int(input("Enter your age : "))
# day=input("Enter day name : ")

# # this is ternary operator it should return value
# # and we can assugn vaklues to variables in () paranthesis 
# price=12 if age>=18 else 8

# price=price=price-2 if day.upper() == "WEDNESDAY" else price

# print("Your Ticket Price is :",price,sep="")

# Q3

# score=int(input("Enter Score : "))
# if(score>=101):
#     print("plz verify your scores")
#     exit();
    
# if(score>90):
#     grade='A'
# elif score>=80:
#     grade="B"
# elif score>=70:
#     grade="C"
# elif score>=60:
#     grade="D"
# else:
#     grade='F'

# print(f"Grade : {grade}")

#Q4

# year =int(input('Enter year : '))

# if (year%400==0) or (year%4==0 and year%100!=0):
#     print(year,"is leap year")
# else:
#     print(year,"is not a leap year")