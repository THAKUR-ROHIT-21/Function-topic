# 25.Calculate surface area of a cuboid
# Input: user input
# Output: Surface Area = ?

def surface_area_of_cuboid(a,b,c):
    l=a*b
    b= b*c
    h= a*c

    s= 2*(l+b+h)

    return s

num1=float(input("Enter Your cuboid length :- "))
num2=float(input("Enter Your cuboid base :- "))
num3=float(input("Enter Your cuboid height :- "))

res=surface_area_of_cuboid(num1,num2,num3)

print("surface area of a cuboid :-",res)
