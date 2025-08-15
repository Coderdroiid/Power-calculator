n=int(input("Enter the number you want to calculate the power of:"))
power=int(input("Enter the power:"))

for i in range(power - 1):
    n = (n * n)
print("The answer is:")
print(n)