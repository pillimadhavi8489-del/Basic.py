# print even numbers from 1 to 20
i = 0
for i in range(21):
    if i%2==0:
        print(" Even num ")
    else:
          print(" odd num ")

# print those numbers which are div by 2, 3 between 1 to 50
i = 1
for i in range(50):
    if i%2==0:
        print(" Divisible by 2 ")
    elif i%3==0:
         print(" Divisible by 3 ")
    else:
         print("can't divisible by 2,3 ")

  # pattern       
  
Row= int(input(" Enter Row :  "))  
column =  int(input(" Enter Row :  "))    
for i in range(Row):
     for j in range(1,column+1):
          print("*",end=" ")
     print()  
             

