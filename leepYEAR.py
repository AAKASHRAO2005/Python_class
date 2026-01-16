y=int(input("Enter the Year: "))
if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):
    print("This is An LeepYear")
else:
    print("its not an Leep Year")
