# for checking number is palindrome or not

num = input("Enter a number :")
reverse = num[::-1]
if num == reverse:
    print("It is palindrome number")
else:
    print("It is not palindrome number")
