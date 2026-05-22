# 32.If user input is:
# Name: Dev
# Age: 25
# City: Jaipur
# Hobby: Cooking
# Then Output is :
# Meet Dev, a 25-year-old enthusiast from Jaipur.
# When not busy with daily tasks, Dev loves spending time cooking.
# Life in Jaipur keeps Dev energetic and curious every single day.
# With coding as a passion, the future looks creative and inspiring for
# Dev in the Jaipur City.


# First Method

def userInput(name,age,city,hobby):
    print(f""" Meet {name}, a {age}-year-old enthusiast from {city}.
 When not busy with daily tasks, {name} loves spending time {hobby}.
 Life in {city} keeps {name} energetic and curious every single day.
 With coding as a passion, the future looks creative and inspiring for
 {name} in the {city} City.""")


str=input("Enter Your Name :- ")
num=int(input("Enter your Age :- "))
str1=input("Enter Your City :- ")
str2=input("Enter Your Hobby :- ")
userInput(str,num,str1,str2)

# Secound Method

def userInput(name, age, city, hobby):
    return name, age, city, hobby

name = input("Enter Your Name :- ")
age = int(input("Enter your Age :- "))
city = input("Enter Your City :- ")
hobby = input("Enter Your Hobby :- ")

# Store returned values
name, age, city, hobby = userInput(name, age, city, hobby)

print(f"""Meet {name}, a {age}-year-old enthusiast from {city}.
When not busy with daily tasks, {name} loves spending time {hobby}.
Life in {city} keeps {name} energetic and curious every single day.
With coding as a passion, the future looks creative and inspiring for
{name} in the {city} City.""")
