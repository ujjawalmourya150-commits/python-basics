import math

a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))
c = float(input("Enter value of c: "))


if a == 0:
    print("It is not a quadratic equation.")
else:
    D = b ** 2 - 4 * a * c   

    if D > 0:
        root1 = (-b + math.sqrt(D)) / (2 * a)
        root2 = (-b - math.sqrt(D)) / (2 * a)
        print("Two Real and Different Roots")
        print(f"Root 1 = {root1:.2f}")
        print(f"Root 2 = {root2:.2f}")

    elif D == 0:
        root = -b / (2 * a)
        print("Two Real and Equal Roots")
        print(f"Root = {root:.2f}")

    else:
        print("Roots are Complex")
