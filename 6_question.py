# 26.Square of sum: (x + y)²
# Input: user input
# Output: ?

def sum(a,b):
    s=(a+b)**2
    return s

num1=float(input("Enter The Value of X :- "))
num2=float(input("Enter The Value of Y :- "))
res=sum(num1,num2)
print(f"value is (x+y) :-{res}")