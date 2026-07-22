# with temp variable

a = int(input("enter a  value : "))
b = int(input(" enter b  value : "))
print(" before swap : ",a,b)
temp = a
a = b
b = temp
print("after swap : ",a,b)

# without temp variable

a = int(input("enter a  value : "))
b = int(input(" enter b  value : "))
print(" before swap : ",a,b)
a = a+b
b= a-b
a = a-b
print("after swap : ",a,b)
