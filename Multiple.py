num = int(input("Enter a number: "))
last_digit = num % 10

if last_digit % 5 == 0:
    print("The last digit is divisible by 5.")
else:
    print("The last digit is not divisible by 5.")