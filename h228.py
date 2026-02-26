Num1 =int(input("Enter a Number 1 :"))
Num2 =int(input("Enter a Number 2 :"))
lcm = 1
maxi = max(Num1,Num2)

for i in range(maxi,Num1*Num2+1):
    if i % Num1==0 and i % Num2==0:
        lcm = i
        break
print(f"Lcm is {lcm}")
    