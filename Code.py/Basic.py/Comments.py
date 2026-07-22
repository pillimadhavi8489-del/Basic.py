# input Formatting : 
# string input
a = input (" enter student name = ")

#int input
b = int(input("enter age =  "))

#float input
c = float(input("enter CGPA =  "))
print(" student name = ",a)
print( "Age = ",b)
print( " CGPA = ",c)

# Taking Multiple Inputs :
a,b = input("enter  name and surname  : " ).split( )
print(" Name  = ",a)
print(" surname =  ",b)
# example......2
a, b, c = map(int, input("Enter three numbers: ").split())
print("Sum: = ", a + b + c)

###### output Formatting : #########
# 1. Objects: Printing multiple values or variables
name = " Madhu"
age = 30
print("Name:", name, "Age:", age)

# 2. Sep: Changing the separator between items
print("pilli", "Madhavi", sep="  ")

## 3. End: Printing without a newline at the end
print("Loading", end="... ")
print("Done!")

# 4. f-Strings: Structured string formatting
name = "Alice"
age = 30
print(f"name: {name} age: {age}")