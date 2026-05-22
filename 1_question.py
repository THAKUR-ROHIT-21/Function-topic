# 01. Calculate area of a triangle
# Input: user input
# Output: Area = ?

def area_of_trigle(a,b):

    area= 1/2*a*b
    return area

num1= float(input("Enter Your Base value :-  "))
num2= float(input("Enter Your Height value :- "))
res=area_of_trigle(num1, num2)
print("Area os tringle :- ", res)
