# 25.Evaluate: (a + b)(a - b)
# Input: user Input
# Output: ?


def evalute(x,y):
    a=x+y
    b=x-y
    c=a*b
    return c    
num=float(input("Enter your Evalute1 number :-"))
num1=float(input("Enter your Evalute2 number :-"))
res=evalute(num,num1)
print(f"the value of (a+b)(a-b) :- {res}")


