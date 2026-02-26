sub1 = float(input("Enter the marks of Maths :"))
sub2 = float(input("Enter the marks of Hindi :"))
sub3 = float(input("Enter the marks of English :"))
sub4 = float(input("Enter the marks of Science :"))
sub5 = float(input("Enter the marks of Social :"))

total = sum([sub1,sub2,sub3,sub4,sub5])
percentage = total/5
print(f"Total marks is {total}\nPercantage is {percentage:.2f}")