import math
x1 = float(input("Enter value of x1: "))
x2 = float(input("Enter value of x2: "))
y1 = float(input("Enter value of y1: "))
y2 = float(input("Enter value of y2: "))

x = (x2-x1)**2
y = (y2-y1)**2

dist = math.sqrt(x+y)
print(f"The Distance between 2 points is {dist}")

# Also use dist = math.hypot(x2 - x1, y2 - y1) , it will directly find the distance between 2 points 
