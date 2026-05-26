root = int(input("Enter the exponent : "))
rooth = str(root)

match root:
    case 1:
        rooth = "1st"
    case 2:
        rooth = "square"
    case 3:
        rooth = "cube"
    case _:
        rooth = str(root) + "th"

num = int(input(str(rooth) + " root of : "))

for i in range(1, num):
    if i**root == num:
        print(str(rooth) + " root of " + str(num) + " is " + str(i))
        break
else:
    print("Root not found.")