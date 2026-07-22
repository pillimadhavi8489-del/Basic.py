###### Print even numbers from 1 to 20
num = int(input(" Enter a value : "))
while num <= 20:
    if num % 2 == 0:
        print(num)
    num += 1  # Increments by 1 in each step

##### sum of N natural numbers

N = int(input("Enter N: "))

if N <=1:
    print("Please enter a positive natural number : ")
else:
    total_sum = 0
    i = 1

    while i <= N:
        total_sum += i
        i += 1

    print(f"Sum of first {N} natural numbers is: {total_sum}")


