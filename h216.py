p = float(input("Enter the Principle :"))
r = float(input("Enter the Rate :"))
t = float(input("Enter the time :"))

ci = p * (1 + r/100) ** t - p
print(f"the Compound interest will be {ci:.2f}")