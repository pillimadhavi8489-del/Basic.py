###### Print even numbers from 1 to 20
num = int(input(" Enter a value : "))
while num <= 20:
    if num % 2 == 0:
        print(num)
    num += 1  # Increments by 1 in each step
