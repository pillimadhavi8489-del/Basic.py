# Arithamatic : use to perform basic mathamatical operation
#  like addition((+),sub(-),mul(*),div(/),modulo(%),floordiv(//)
# programm :
a= int(input("enter a value :  "))
b= int(input(" enter b value : "))
print( " add : ",a+b)
print( " sub : ",a-b)
print( " mul: ",a*b)
print( " div : ",a/b)
print( " floor div : ",a//b)

#relational(or)comparison
# it compari two  values and return eaither  true or false values
a = int(input("enter a value :  "))
b = int(input(" enter b value : "))
print(a>b)
print(a<=b)
print(b>a)

# Logical Operaters : used to combine conditional statements 
# lagic operaters in python 
# Logical AND : return "true",if both the operands are true
# syntax : x and y
# Programming : 
age = int(input("enter  age :  "))
gender =input(" enter gender : ")
if age>=18 and gender =="femail":
    print("Eligible to vote")
else:
    print(" not eligible ")
        
# Lagical OR : return " True" eaither one of operand is true
# Syntax : x or y
# Programming : 
age = int(input("enter  age :  "))
gender =input(" enter gender : ")
if age>=18 or gender =="femail":
    print("Eligible to vote")
else:
    print(" not eligible ")

# Lagical NOT : return " true " if operand is false
# Syntax : !x
# programming:
a = int(input("enter a value :  "))
b = int(input("enter b value :  "))
if not a>b:
    print(" yes ")
#       

#  
#
#  
