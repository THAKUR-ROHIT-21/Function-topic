# 34.Ask the user:
# ● movie :-  Name
# ● Viewer Name
# ● Seat Number
# ● Show Time
# Output format:
# 🎬 movie :-  Ticket 🎟️
# ------------------------
# movie :-  : <movie :-  Name>
# Name : <Viewer Name>
# Seat No : <Seat Number>
# Time : <Show Time>
# Enjoy the show!
# first method 

def user(a,b,c,d):
    return a,b,c,d

str1=input("Enter Your movie name :- ")
str2=input("Enter Your Name :- ")
num=input("Enter your sheet number :- ")
str3=input("Enter Your time :- ")

a,b,c,d= user(str1,str2,num,str3)

print("\n--- Ticket Details ---")
print("Movie Name :-", a)
print("Your Name  :-", b)
print("Seat Number :-", c)
print("Time  :", d)

print("Enjoy the show!")

# Secound Method 

# def user(movie, name, seat, time):
#     print("\n--- Ticket Details ---")
#     print("Movie Name :-", movie)
#     print("Your Name  :-", name)
#     print("Seat Number :-", seat)
#     print("Time  :", time)

# movie = input("Enter Your movie name :- ")
# name = input("Enter Your Name :- ")
# seat = input("Enter your seat number :- ")
# time = input("Enter Your time :- ")

# user(movie, name, seat, time)
# print("Enjoy the show!")