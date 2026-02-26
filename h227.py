Num1 =int(input("Enter a Number 1 :"))
Num2 =int(input("Enter a Number 2 :"))
Hcf = 1
mini = min(Num1,Num2)

for i in range(1,mini+1):
    if Num1%i==0 and Num2%i==0:
        Hcf = i
print(f"Hcf is {Hcf}")
    