def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)

count = int(input("Enter number of terms: "))

if count <= 0:
    print("Please enter a positive integer.")
else:
    for i in range(count):
        print(fib(i), end=" ")