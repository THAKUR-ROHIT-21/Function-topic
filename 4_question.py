# 24.Calculate volume of a cube
# Input: user input
# Output: Volume = ?

def value_of_cube(a):
    v=a**2
    return v

num =float(input("Enter side of cube :- "))
res=value_of_cube(num)
print("the volume of a cube",res)

