age =int(input("enter your age :"))
height = int(input("enter your height"))
if age>=12 and height>=140:
    print("you can ride the roller coaster")
else:
    print("you cannot ride the roller coaster")

#question no>2

color=input("enter a color(red,yellow,green):")
if color.lower() == "red":
    print("stop")
elif color.lower() == "yellow":
    print("get ready")
elif color.lower() =="green":
     print ("go")
else:
    print("invalid color")

    #question no .3

number=int(input('enter a number between 1 to 4:'))
match number:
    case 1: 
        print('spring')
    case 2: 
        print('summer')
    case 3: 
        print('autumn')
    case 4: 
        print('winter')
    case _:
     print ('invalid season')


#question 4
username='admin'
password='password123'
entered_username = input('enter a username:')
entered_password = input('enter a password')
if entered_username==username:
elif entered_password== password:
        print("valid password")
        is_username_valid=False
else:
    is_username_valid = True
if password =="password123":
     print("correct password")
     is_password_valid =True
elif password != "password123":
    print ("incorrect password")
    is_username_valid = False

if is_username_valid == True and is_password_valid ==True:
    print("logged in successfully")
else:
    print("check your info again")
 
#question 5
a = int(input("enter your age"))
i = int(input("enter your income"))
c = (int("enter your credit"))
if a >= 21 and age <= 60 and i >= 3000 and c >= 700:
    print("loan approved")

else:
    if not ( 21<= age <= 60):
        print("age must be between 21 and 60")
    elif i < 3000:
        print("monthly income must be at least 30,000")
    elif c < 700:
        print("credit score must be at least 700")

#question 6
age= int(input("enter your age:"))
memeber = input(" do you have membeship card (yes/no)").lower()
if age < 12:
    print("your ticket is free.")
elif age >= 12 and age <=60:
    print("the cost is Rs.150")
else:
    print("the cost is Rs.200")

elif age >60:
print("senior citizen discount applied.The price is Rs.100")


#question 7

sal = float(input("enter your salary:"))
yrs = int(input(" enter your years of services:"))
if yrs > 5:
    bonus= 0.05*sal
    print("bonus amount:", bonus)
else:
    print("no bonus.")


#question 8

radius= int(input("enter the radius of circle"))
pie = 22/7
area = pie*radius*2
print(f"area is {area}")


#question 9

a= int(input("enter your age"))
g = input("enter your gender :"), upper()
d = int(input("enter the number of days:"))
if 18 <=a < 30:
elif g == "M":
    wage/day = 700
elif g == "F":
    wage/day = 750
elif 30 <= a <=40:
 if g == "M":
        wage/day = 800
 elif g == "F":
     wage/day = 850

else:
    print("invalid age range")


totalwage = wage/day * days
print(f"wage/day is : {wage/days}")
print(f"toral wage is : {totalwage}")


#question 10
num=int(input("enter a number:"))
if n%3 ==0 and n%5 == 0:
    print("fizz buzz")
elif n%3 ==0 and n%5 !=0:
    print("fizz")
elif n%5 == 0 n%3 !=0:
   print("buzz")
else:
    n%3 !=0 and n%5 !=0
    print(n)